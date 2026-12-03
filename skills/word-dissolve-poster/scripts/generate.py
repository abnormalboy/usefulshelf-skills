#!/usr/bin/env python3
"""Generate an offline interactive canvas experience. Python 3.10+."""
import argparse, html, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULTS = {
    'title': 'Words have weight.',
    'accent': '#e9ff68',
    'density': 4,
}


def render(params):
    if not isinstance(params, dict):
        raise ValueError('Configuration must be an object')
    allowed = set(DEFAULTS) | {'lang', 'phrase'}
    if set(params) - allowed:
        raise ValueError('Unknown parameters: ' + ', '.join(sorted(set(params) - allowed)))
    lang = params.get('lang')
    if lang is not None and lang not in ('en', 'zh'):
        raise ValueError('lang must be en or zh')
    data = {**DEFAULTS, **{k: v for k, v in params.items() if k in DEFAULTS}}
    if not isinstance(data['title'], str) or not 1 <= len(data['title'].strip()) <= 300:
        raise ValueError('title requires 1–300 characters')
    if not isinstance(data['accent'], str) or not re.fullmatch(r'#[0-9a-fA-F]{3}(?:[0-9a-fA-F]{3})?', data['accent']):
        raise ValueError('accent must be a 3- or 6-digit hex color')
    density = data['density']
    if isinstance(density, bool) or not isinstance(density, int) or not 3 <= density <= 8:
        raise ValueError('density must be an integer between 3 and 8')
    phrase = params.get('phrase')
    if phrase is not None:
        if not isinstance(phrase, str) or not 1 <= len(phrase.strip()) <= 36:
            raise ValueError('phrase requires 1–36 characters')
        phrase = phrase.strip()
    custom_title = 'title' in params
    config = {
        'title': data['title'] if custom_title else None,
        'accent': data['accent'],
        'density': density,
        'phrase': phrase,
        'customTitle': custom_title,
    }
    values = {
        'title': html.escape(data['title'], quote=True),
        'accent': data['accent'],
        'htmlLang': 'zh-CN' if lang == 'zh' else 'en',
        'htmlLangAttr': f'data-skill-lang="{lang}"' if lang else '',
        'titleCustomAttr': 'data-skill-custom-text="1"' if custom_title else '',
        'config': json.dumps(config, ensure_ascii=True).replace('<', '\\u003c').replace('>', '\\u003e').replace('&', '\\u0026'),
    }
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
    parser.add_argument('--title')
    parser.add_argument('--accent')
    parser.add_argument('--density', type=int)
    parser.add_argument('--phrase')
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
