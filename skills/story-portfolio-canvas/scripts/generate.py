#!/usr/bin/env python3
"""Generate a standalone offline interactive page (Python 3.10+)."""
import argparse, html, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULTS = {
    'title': '每个作品，都有故事。',
    'subtitle': '翻阅一间独立工作室的创作笔记，发现每个小作品背后的想法。',
    'accent': '#d9724e',
    'bg': '#131513',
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
    for key in ('title', 'subtitle'):
        if not isinstance(data[key], str) or not data[key].strip():
            raise ValueError(key + ' must be nonempty text')
    for key in ('accent', 'bg'):
        if not isinstance(data[key], str) or not re.fullmatch(r'#[0-9a-fA-F]{3}(?:[0-9a-fA-F]{3})?', data[key]):
            raise ValueError(key + ' must be a 3- or 6-digit hex color')
    values = {key: html.escape(value, quote=True) for key, value in data.items()}
    values['htmlLang'] = 'zh-CN' if lang == 'zh' else 'en'
    values['htmlLangAttr'] = f'data-skill-lang="{lang}"' if lang else ''
    values['titleCustomAttr'] = 'data-skill-custom-text="1"' if 'title' in params else ''
    values['subtitleCustomAttr'] = 'data-skill-custom-text="1"' if 'subtitle' in params else ''
    data['customTitle'] = 'title' in params
    data['customSubtitle'] = 'subtitle' in params
    values['config'] = json.dumps(data, ensure_ascii=True).replace('<', '\\u003c').replace('>', '\\u003e').replace('&', '\\u0026')
    tpl = (ROOT / 'templates/index.template.html').read_text(encoding='utf-8')
    tpl = re.sub(
        r'[ \t]*\{\{([a-zA-Z0-9_]+Attr)\}\}',
        lambda m: (' ' + values[m[1]]) if values[m[1]] else '',
        tpl,
    )
    return re.sub(r'\{\{([a-zA-Z0-9_]+)\}\}', lambda match: values[match[1]], tpl)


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
