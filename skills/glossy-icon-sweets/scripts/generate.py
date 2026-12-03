#!/usr/bin/env python3
"""Generate a standalone offline interactive page (Python 3.10+)."""
import argparse, html, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULTS = {
    'title': 'A little gloss goes a long way.',
    'subtitle': 'Pick a shape, tune the light, and take a little happy icon home.',
    'accent': '#6f4b99',
    'bg': '#f3f0e9',
}
ZH_DEFAULTS = {
    'title': '给界面，一点甜。',
    'subtitle': '挑一个形状，调一束光，把喜欢的小图标带走。',
}
TEXT_KEYS = ('title', 'subtitle')
COLOR_KEYS = ('accent', 'bg')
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
        raise ValueError('Unknown parameters: ' + ', '.join(sorted(unknown)))
    lang = params.get('lang')
    if lang is not None and lang not in ('en', 'zh'):
        raise ValueError('lang must be en or zh')
    base = {**DEFAULTS, **(ZH_DEFAULTS if lang == 'zh' else {})}
    data = {**base, **{k: v for k, v in params.items() if k != 'lang'}}
    for key in TEXT_KEYS:
        if not isinstance(data[key], str) or not data[key].strip():
            raise ValueError(key + ' must be nonempty text')
    for key in COLOR_KEYS:
        if not isinstance(data[key], str) or not HEX_RE.fullmatch(data[key]):
            raise ValueError(key + ' must be a 3- or 6-digit hex color')
    custom_title = 'title' in params and params['title'] not in (DEFAULTS['title'], ZH_DEFAULTS['title'])
    custom_subtitle = 'subtitle' in params and params['subtitle'] not in (DEFAULTS['subtitle'], ZH_DEFAULTS['subtitle'])
    custom_fields = set()
    if custom_title:
        custom_fields.add('title')
    if custom_subtitle:
        custom_fields.add('subtitle')
    values = {key: html.escape(value, quote=True) for key, value in data.items()}
    data['customTitle'] = custom_title
    data['customSubtitle'] = custom_subtitle
    values['config'] = (
        json.dumps(data, ensure_ascii=True)
        .replace('<', '\\u003c')
        .replace('>', '\\u003e')
        .replace('&', '\\u0026')
    )
    template = (ROOT / 'templates/index.template.html').read_text(encoding='utf-8')
    rendered = re.sub(r'\{\{([a-z]+)\}\}', lambda match: values[match[1]], template)
    return apply_lang_and_custom(rendered, lang, custom_fields)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('-o', '--output', required=True, type=Path)
    parser.add_argument('-p', '--params', type=Path, help='JSON configuration file')
    parser.add_argument('--lang', choices=['en', 'zh'], default=None, help='Pin output language (en or zh)')
    for key in DEFAULTS:
        parser.add_argument('--' + key)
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
