#!/usr/bin/env python3
"""Generate an offline interactive HTML page. Requires Python 3.10+."""
import argparse, html, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULTS = {
    'title': 'A tiny sticker studio.',
    'subtitle': 'Pick a collection. Make it yours. Take a little joy with you.',
    'accent': '#f06c45',
    'sticker_size': 92,
}
TEXT_KEYS = ('title', 'subtitle')
HEX_RE = re.compile(r'#[0-9a-fA-F]{3}(?:[0-9a-fA-F]{3})?')


def apply_lang_and_custom(markup: str, lang: str | None, custom_fields: set[str]) -> str:
    if lang == 'zh':
        html_tag = '<html lang="zh-CN" data-skill-lang="zh">'
    elif lang == 'en':
        html_tag = '<html lang="en" data-skill-lang="en">'
    else:
        html_tag = '<html lang="en">'
    markup = re.sub(r'<html\b[^>]*>', html_tag, markup, count=1)
    return re.sub(
        r'\s+data-skill-field="([a-zA-Z0-9_]+)"',
        lambda m: ' data-skill-custom-text="1"' if m.group(1) in custom_fields else '',
        markup,
    )


def render(params):
    if not isinstance(params, dict):
        raise ValueError('Configuration must be an object')
    allowed = set(DEFAULTS) | {'lang'}
    unknown = set(params) - allowed
    if unknown:
        raise ValueError('Unknown configuration parameter: ' + ', '.join(sorted(unknown)))
    lang = params.get('lang')
    if lang is not None and lang not in ('en', 'zh'):
        raise ValueError('lang must be en or zh')
    data = {**DEFAULTS, **{k: v for k, v in params.items() if k != 'lang'}}
    for key in TEXT_KEYS:
        if not isinstance(data[key], str) or not 1 <= len(data[key].strip()) <= 2000:
            raise ValueError(key + ' must contain 1–2000 characters')
    if not isinstance(data['accent'], str) or not HEX_RE.fullmatch(data['accent']):
        raise ValueError('accent must be a 3- or 6-digit hex color')
    value = data['sticker_size']
    if isinstance(value, bool) or not isinstance(value, int) or not 48 <= value <= 140:
        raise ValueError('sticker_size must be an integer between 48 and 140')
    custom_fields = {k for k in TEXT_KEYS if k in params and params[k] != DEFAULTS[k]}
    replacements = {k: html.escape(str(v), quote=True) for k, v in data.items()}
    replacements['config'] = (
        json.dumps(data, ensure_ascii=True)
        .replace('<', '\\u003c')
        .replace('>', '\\u003e')
        .replace('&', '\\u0026')
    )
    template = (ROOT / 'templates/index.template.html').read_text(encoding='utf-8')
    rendered = re.sub(r'\{\{([a-z_]+)\}\}', lambda m: replacements[m[1]], template)
    return apply_lang_and_custom(rendered, lang, custom_fields)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('-o', '--output', type=Path, required=True)
    parser.add_argument('-p', '--params', type=Path, help='JSON configuration file')
    parser.add_argument('--lang', choices=['en', 'zh'], default=None, help='Pin output language (en or zh)')
    for key in ('title', 'subtitle', 'accent'):
        parser.add_argument('--' + key)
    parser.add_argument('--sticker-size', type=int)
    args = parser.parse_args()
    try:
        params = json.loads(args.params.read_text(encoding='utf-8')) if args.params else {}
        if not isinstance(params, dict):
            raise ValueError('Configuration must be an object')
        params.update({k: v for k, v in vars(args).items() if k not in ('output', 'params') and v is not None})
        page = render(params)
    except (ValueError, OSError) as error:
        parser.error(str(error))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(page, encoding='utf-8')
    print(args.output)


if __name__ == '__main__':
    main()
