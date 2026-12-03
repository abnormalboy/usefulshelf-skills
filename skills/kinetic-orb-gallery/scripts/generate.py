#!/usr/bin/env python3
"""Render a self-contained interactive HTML experience."""
import argparse
import html
import json
import math
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULTS = {
    'brand': 'OBJECT STUDIES',
    'title': 'A little out of orbit.',
    'subtitle': 'An interactive collection of shape, rhythm and possibility.',
    'accent': '#b64828',
    'speed': 0.6,
}
TEXT_KEYS = ('brand', 'title', 'subtitle')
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
        raise ValueError('Parameters must be a JSON object')
    allowed = set(DEFAULTS) | {'lang'}
    unknown = set(params) - allowed
    if unknown:
        raise ValueError('Unknown parameter: ' + ', '.join(sorted(unknown)))
    lang = params.get('lang')
    if lang is not None and lang not in ('en', 'zh'):
        raise ValueError('lang must be en or zh')
    data = {**DEFAULTS, **{k: v for k, v in params.items() if k != 'lang'}}
    for key in TEXT_KEYS:
        if not isinstance(data[key], str) or not data[key].strip() or len(data[key]) > 180:
            raise ValueError(key + ' must be 1–180 characters')
    if not isinstance(data['accent'], str) or not HEX_RE.fullmatch(data['accent']):
        raise ValueError('accent must be a 3- or 6-digit hex color')
    speed = data['speed']
    if isinstance(speed, bool) or not isinstance(speed, (int, float)) or not math.isfinite(speed) or not 0 <= speed <= 2:
        raise ValueError('speed must be a number from 0 to 2')
    custom_fields = {k for k in TEXT_KEYS if k in params and params[k] != DEFAULTS[k]}
    replacements = {key: html.escape(str(value), quote=True) for key, value in data.items()}
    template = (ROOT / 'templates/index.template.html').read_text(encoding='utf-8')
    rendered = re.sub(r'@@([a-z]+)@@', lambda m: replacements[m[1]], template)
    return apply_lang_and_custom(rendered, lang, custom_fields)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('-o', '--output', type=Path, required=True)
    parser.add_argument('-p', '--params', type=Path, help='JSON configuration file')
    parser.add_argument('--lang', choices=['en', 'zh'], default=None, help='Pin output language (en or zh)')
    for key in ('brand', 'title', 'subtitle', 'accent'):
        parser.add_argument('--' + key)
    parser.add_argument('--speed', type=float)
    args = parser.parse_args()
    try:
        params = json.loads(args.params.read_text(encoding='utf-8')) if args.params else {}
        if not isinstance(params, dict):
            raise ValueError('Parameters must be a JSON object')
        params.update({key: value for key, value in vars(args).items() if key not in ('output', 'params') and value is not None})
        result = render(params)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(result, encoding='utf-8')
    except (ValueError, OSError) as error:
        parser.error(str(error))
    print('Generated ' + str(args.output))


if __name__ == '__main__':
    main()
