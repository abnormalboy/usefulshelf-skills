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
    'brand': 'FRAME / 07',
    'title': 'A collection of perspectives.',
    'subtitle': 'Independent studies in form, color and movement.',
    'accent': '#d6ef82',
    'speed': 0.8,
}


def render(params):
    if not isinstance(params, dict):
        raise ValueError('Parameters must be a JSON object')
    allowed = set(DEFAULTS) | {'lang'}
    if set(params) - allowed:
        raise ValueError('Unknown parameter: ' + ', '.join(sorted(set(params) - allowed)))
    lang = params.get('lang')
    if lang is not None and lang not in ('en', 'zh'):
        raise ValueError('lang must be en or zh')
    data = {**DEFAULTS, **{k: v for k, v in params.items() if k != 'lang'}}
    for key in ('brand', 'title', 'subtitle'):
        if not isinstance(data[key], str) or not data[key].strip() or len(data[key]) > 180:
            raise ValueError(key + ' must be 1–180 characters')
    if not isinstance(data['accent'], str) or not re.fullmatch(r'#[0-9a-fA-F]{3}(?:[0-9a-fA-F]{3})?', data['accent']):
        raise ValueError('accent must be a 3- or 6-digit hex color')
    speed = data['speed']
    if isinstance(speed, bool) or not isinstance(speed, (int, float)) or not math.isfinite(speed) or not 0 <= speed <= 2:
        raise ValueError('speed must be a number from 0 to 2')
    replacements = {key: html.escape(str(value), quote=True) for key, value in data.items()}
    replacements['htmlLang'] = 'zh-CN' if lang == 'zh' else 'en'
    replacements['htmlLangAttr'] = f'data-skill-lang="{lang}"' if lang else ''
    replacements['brandCustomAttr'] = 'data-skill-custom-text="1"' if 'brand' in params else ''
    replacements['titleCustomAttr'] = 'data-skill-custom-text="1"' if 'title' in params else ''
    replacements['subtitleCustomAttr'] = 'data-skill-custom-text="1"' if 'subtitle' in params else ''
    tpl = (ROOT / 'templates/index.template.html').read_text(encoding='utf-8')
    tpl = re.sub(
        r'[ \t]*@@([a-zA-Z0-9_]+Attr)@@',
        lambda m: (' ' + replacements[m[1]]) if replacements[m[1]] else '',
        tpl,
    )
    return re.sub(r'@@([a-zA-Z0-9_]+)@@', lambda m: replacements[m[1]], tpl)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('-o', '--output', type=Path, required=True)
    parser.add_argument('-p', '--params', type=Path)
    for key in ('brand', 'title', 'subtitle', 'accent'):
        parser.add_argument('--' + key)
    parser.add_argument('--speed', type=float)
    parser.add_argument('--lang', choices=['en', 'zh'])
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
