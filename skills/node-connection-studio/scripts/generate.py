#!/usr/bin/env python3
"""Generate a self-contained bilingual HTML page (Python 3.10+)."""
import argparse, html, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULTS = {
    'title': '给灵感接上线。',
    'accent': '#e57950',
    'phrase': 'MAKE SMALL THINGS MATTER',
    'curvature': 90,
}
TEXT_KEYS = ['phrase']
RANGES = {'curvature': (30, 200)}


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
    for key in ['title'] + TEXT_KEYS:
        limit = 2000 if key == 'title' else 160
        if not isinstance(data[key], str) or not 1 <= len(data[key].strip()) <= limit:
            raise ValueError(key + ' must be non-empty text within ' + str(limit) + ' characters')
    if not isinstance(data['accent'], str) or not re.fullmatch(r'#[0-9a-fA-F]{3}(?:[0-9a-fA-F]{3})?', data['accent']):
        raise ValueError('accent must be a 3- or 6-digit hex color')
    for key, (lo, hi) in RANGES.items():
        value = data[key]
        if isinstance(value, bool) or not isinstance(value, int) or not lo <= value <= hi:
            raise ValueError(key + ' must be an integer from ' + str(lo) + ' to ' + str(hi))
    repl = {key: html.escape(str(value), quote=True) for key, value in data.items()}
    repl['htmlLang'] = 'zh-CN' if lang == 'zh' else 'en'
    repl['htmlLangAttr'] = f'data-skill-lang="{lang}"' if lang else ''
    repl['titleCustomAttr'] = 'data-skill-custom-text="1"' if 'title' in params else ''
    repl['phraseCustomAttr'] = 'data-skill-custom-text="1"' if 'phrase' in params else ''
    data['customTitle'] = 'title' in params
    data['customText'] = [key for key in TEXT_KEYS if key in params]
    repl['config'] = json.dumps(data, ensure_ascii=True).replace('<', '\\u003c').replace('>', '\\u003e').replace('&', '\\u0026')
    tpl = (ROOT / 'templates/index.template.html').read_text(encoding='utf-8')
    tpl = re.sub(
        r'[ \t]*\{\{([a-zA-Z0-9_]+Attr)\}\}',
        lambda m: (' ' + repl[m[1]]) if repl[m[1]] else '',
        tpl,
    )
    return re.sub(r'\{\{([a-zA-Z0-9_]+)\}\}', lambda m: repl[m[1]], tpl)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('-o', '--output', required=True, type=Path)
    parser.add_argument('-p', '--params', type=Path)
    for key in ['title', 'accent'] + TEXT_KEYS:
        parser.add_argument('--' + key.replace('_', '-'))
    for key in RANGES:
        parser.add_argument('--' + key.replace('_', '-'), type=int)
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
