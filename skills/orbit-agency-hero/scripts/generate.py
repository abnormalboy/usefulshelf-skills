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
    'brand': 'FORMA®',
    'title': 'A different perspective.',
    'subtitle': 'Independent minds. Extraordinary outcomes.',
    'accent': '#315c48',
    'speed': 0.45,
}
HEX_RE = re.compile(r'#[0-9a-fA-F]{3}(?:[0-9a-fA-F]{3})?')


def validate_projects(projects):
    if not isinstance(projects, list) or not 2 <= len(projects) <= 12:
        raise ValueError('projects must be a list of 2–12 entries')
    cleaned = []
    for item in projects:
        if not isinstance(item, dict):
            raise ValueError('Each project must be an object')
        unknown = set(item) - {'name', 'category', 'description', 'colors', 'mark'}
        if unknown:
            raise ValueError('Unknown project field: ' + ', '.join(sorted(unknown)))
        entry = {}
        for key, limit in (('name', 80), ('category', 60), ('description', 300)):
            val = item.get(key)
            if not isinstance(val, str) or not 1 <= len(val.strip()) <= limit:
                raise ValueError(f'project.{key} must be 1–{limit} characters')
            entry[key] = val.strip()
        if 'colors' in item:
            colors = item['colors']
            if (
                not isinstance(colors, list)
                or len(colors) != 2
                or not all(isinstance(c, str) and HEX_RE.fullmatch(c) for c in colors)
            ):
                raise ValueError('project.colors must be two 3- or 6-digit hex colors')
            entry['colors'] = colors
        if 'mark' in item:
            mark = item['mark']
            if not isinstance(mark, str) or not 1 <= len(mark.strip()) <= 4:
                raise ValueError('project.mark must be 1–4 characters')
            entry['mark'] = mark.strip()
        cleaned.append(entry)
    return cleaned


def render(params):
    if not isinstance(params, dict):
        raise ValueError('Parameters must be a JSON object')
    allowed = set(DEFAULTS) | {'lang', 'projects'}
    if set(params) - allowed:
        raise ValueError('Unknown parameter: ' + ', '.join(sorted(set(params) - allowed)))
    lang = params.get('lang')
    if lang is not None and lang not in ('en', 'zh'):
        raise ValueError('lang must be en or zh')
    projects = validate_projects(params['projects']) if 'projects' in params else None
    data = {**DEFAULTS, **{k: v for k, v in params.items() if k not in ('lang', 'projects')}}
    for key in ('brand', 'title', 'subtitle'):
        if not isinstance(data[key], str) or not data[key].strip() or len(data[key]) > 180:
            raise ValueError(key + ' must be 1–180 characters')
    if not isinstance(data['accent'], str) or not HEX_RE.fullmatch(data['accent']):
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
    config = {
        'accent': data['accent'],
        'speed': speed,
        'projects': projects,
    }
    replacements['config'] = (
        json.dumps(config, ensure_ascii=True)
        .replace('<', '\\u003c')
        .replace('>', '\\u003e')
        .replace('&', '\\u0026')
    )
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
