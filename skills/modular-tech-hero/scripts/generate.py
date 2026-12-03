#!/usr/bin/env python3
"""Generate a self-contained infrastructure landing page and interactive demo."""
import argparse, html, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULTS = {
    'brand': 'VECTOR',
    'title': 'Less plumbing. More possibility.',
    'description': 'Turn complex documents into dependable workflows. One modular platform for everything you build next.',
    'accent': '#b6ec85',
}


def render(params):
    if not isinstance(params, dict):
        raise ValueError('Configuration must be an object')
    allowed = set(DEFAULTS) | {'lang'}
    if set(params) - allowed:
        raise ValueError('Unknown parameters: ' + ', '.join(sorted(set(params) - allowed)))
    lang = params.get('lang')
    if lang is not None and lang not in ('en', 'zh'):
        raise ValueError('lang must be en or zh')
    data = {**DEFAULTS, **{k: v for k, v in params.items() if k != 'lang'}}
    for key, limit in (('brand', 24), ('title', 120), ('description', 300)):
        if not isinstance(data[key], str):
            raise ValueError(f'{key} requires 1–{limit} characters')
        val = data[key].strip()
        if not 1 <= len(val) <= limit:
            raise ValueError(f'{key} requires 1–{limit} characters')
        data[key] = val
    if not isinstance(data['accent'], str) or not re.fullmatch(r'#[0-9a-fA-F]{3}(?:[0-9a-fA-F]{3})?', data['accent']):
        raise ValueError('accent must be a 3- or 6-digit hex color')
    values = {k: html.escape(v, quote=True) for k, v in data.items()}
    values['htmlLang'] = 'zh-CN' if lang == 'zh' else 'en'
    values['htmlLangAttr'] = f'data-skill-lang="{lang}"' if lang else ''
    values['brandCustomAttr'] = 'data-skill-custom-text="1"' if 'brand' in params else ''
    values['titleCustomAttr'] = 'data-skill-custom-text="1"' if 'title' in params else ''
    values['descriptionCustomAttr'] = 'data-skill-custom-text="1"' if 'description' in params else ''
    tpl = (ROOT / 'templates/index.template.html').read_text(encoding='utf-8')
    tpl = re.sub(
        r'[ \t]*\{\{([a-zA-Z0-9_]+Attr)\}\}',
        lambda m: (' ' + values[m[1]]) if values[m[1]] else '',
        tpl,
    )
    return re.sub(r'\{\{([a-zA-Z0-9_]+)\}\}', lambda m: values[m[1]], tpl)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('-o', '--output', required=True, type=Path)
    parser.add_argument('-p', '--params', type=Path)
    for key in DEFAULTS:
        parser.add_argument('--' + key)
    parser.add_argument('--lang', choices=['en', 'zh'])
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
