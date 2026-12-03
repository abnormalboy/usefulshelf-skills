#!/usr/bin/env python3
"""Generate a self-contained bilingual HTML page (Python 3.10+)."""
import argparse, html, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULTS = {
    'title': 'Every message has a next step.',
    'accent': '#376c82',
    'contact': 'Milo',
    'latency': 900,
}
ZH_DEFAULTS = {
    'title': '每条消息，都有下一步。',
    'contact': '小满',
}
TEXT_KEYS = ['contact']
RANGES = {'latency': (150, 3000)}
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
    base = {**DEFAULTS, **(ZH_DEFAULTS if lang == 'zh' else {})}
    data = {**base, **{k: v for k, v in params.items() if k != 'lang'}}
    for key in ['title'] + TEXT_KEYS:
        limit = 2000 if key == 'title' else 160
        if not isinstance(data[key], str) or not 1 <= len(data[key].strip()) <= limit:
            raise ValueError(key + ' must be non-empty text within ' + str(limit) + ' characters')
    if not isinstance(data['accent'], str) or not HEX_RE.fullmatch(data['accent']):
        raise ValueError('accent must be a 3- or 6-digit hex color')
    for key, (lo, hi) in RANGES.items():
        value = data[key]
        if isinstance(value, bool) or not isinstance(value, int) or not lo <= value <= hi:
            raise ValueError(key + ' must be an integer from ' + str(lo) + ' to ' + str(hi))
    custom_title = 'title' in params and params['title'] not in (DEFAULTS['title'], ZH_DEFAULTS['title'])
    custom_text = [
        key for key in TEXT_KEYS
        if key in params and params[key] not in (DEFAULTS[key], ZH_DEFAULTS.get(key))
    ]
    custom_fields = set(custom_text)
    if custom_title:
        custom_fields.add('title')
    repl = {key: html.escape(str(value), quote=True) for key, value in data.items()}
    data['customTitle'] = custom_title
    data['customText'] = custom_text
    repl['config'] = (
        json.dumps(data, ensure_ascii=True)
        .replace('<', '\\u003c')
        .replace('>', '\\u003e')
        .replace('&', '\\u0026')
    )
    template = (ROOT / 'templates/index.template.html').read_text(encoding='utf-8')
    rendered = re.sub(r'\{\{([a-z_]+)\}\}', lambda m: repl[m[1]], template)
    return apply_lang_and_custom(rendered, lang, custom_fields)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('-o', '--output', required=True, type=Path)
    parser.add_argument('-p', '--params', type=Path, help='JSON configuration file')
    parser.add_argument('--lang', choices=['en', 'zh'], default=None, help='Pin output language (en or zh)')
    for key in ['title', 'accent'] + TEXT_KEYS:
        parser.add_argument('--' + key.replace('_', '-'))
    for key in RANGES:
        parser.add_argument('--' + key.replace('_', '-'), type=int)
    args = parser.parse_args()
    try:
        params = json.loads(args.params.read_text(encoding='utf-8')) if args.params else {}
        if not isinstance(params, dict):
            raise ValueError('Configuration must be an object')
        params.update({k: v for k, v in vars(args).items() if k not in ('output', 'params') and v is not None})
        output = render(params)
    except (ValueError, OSError) as error:
        parser.error(str(error))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(output, encoding='utf-8')
    print(args.output)


if __name__ == '__main__':
    main()
