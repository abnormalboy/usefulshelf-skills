#!/usr/bin/env python3
"""Generate an offline interactive HTML page. Requires Python 3.10+."""
import argparse, html, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULTS = {
    'title': 'Make a little delivery.',
    'subtitle': 'Turn any small file into a portable parcel. Everything happens on your device.',
    'accent': '#a6b7ff',
    'max_mb': 16,
}


def render(params):
    if not isinstance(params, dict):
        raise ValueError('Configuration must be an object')
    allowed = set(DEFAULTS) | {'lang'}
    if set(params) - allowed:
        raise ValueError('Unknown configuration parameter')
    lang = params.get('lang')
    if lang is not None and lang not in ('en', 'zh'):
        raise ValueError('lang must be en or zh')
    data = {**DEFAULTS, **{k: v for k, v in params.items() if k != 'lang'}}
    for key in ('title', 'subtitle'):
        if not isinstance(data[key], str) or not 1 <= len(data[key].strip()) <= 2000:
            raise ValueError(key + ' must contain 1–2000 characters')
    if not isinstance(data['accent'], str) or not re.fullmatch(r'#[0-9a-fA-F]{3}(?:[0-9a-fA-F]{3})?', data['accent']):
        raise ValueError('accent must be a 3- or 6-digit hex color')
    value = data['max_mb']
    if isinstance(value, bool) or not isinstance(value, int) or not 1 <= value <= 64:
        raise ValueError('max_mb must be an integer between 1 and 64')
    replacements = {k: html.escape(str(v), quote=True) for k, v in data.items()}
    replacements['htmlLang'] = 'zh-CN' if lang == 'zh' else 'en'
    replacements['htmlLangAttr'] = f'data-skill-lang="{lang}"' if lang else ''
    replacements['titleCustomAttr'] = 'data-skill-custom-text="1"' if 'title' in params else ''
    replacements['subtitleCustomAttr'] = 'data-skill-custom-text="1"' if 'subtitle' in params else ''
    replacements['config'] = json.dumps(data, ensure_ascii=True).replace('<', '\\u003c').replace('>', '\\u003e').replace('&', '\\u0026')
    tpl = (ROOT / 'templates/index.template.html').read_text(encoding='utf-8')
    tpl = re.sub(
        r'[ \t]*\{\{([a-zA-Z0-9_]+Attr)\}\}',
        lambda m: (' ' + replacements[m[1]]) if replacements[m[1]] else '',
        tpl,
    )
    return re.sub(r'\{\{([a-zA-Z0-9_]+)\}\}', lambda m: replacements[m[1]], tpl)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('-o', '--output', type=Path, required=True)
    parser.add_argument('-p', '--params', type=Path)
    for key in ('title', 'subtitle', 'accent'):
        parser.add_argument('--' + key)
    parser.add_argument('--max-mb', type=int)
    parser.add_argument('--lang', choices=['en', 'zh'])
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
