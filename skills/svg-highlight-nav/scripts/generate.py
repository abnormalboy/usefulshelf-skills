#!/usr/bin/env python3
"""Generate a self-contained interactive HTML document."""
import argparse
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULTS = {
    'title': 'Fieldwork®',
    'subtitle': 'An expressive navigation study.',
    'accent': '#dca822',
    'bg': '#f6f3eb',
    'duration': 430,
    'items': [
        {
            'label': 'Home',
            'heading': 'Good things start with a little curiosity.',
            'body': 'Thoughtful digital experiences, built around the small moments that make a lasting impression.',
        },
        {
            'label': 'About',
            'heading': 'A small studio with a wider perspective.',
            'body': 'We are a close-knit team of designers and makers. Our best work happens where clear thinking meets playful exploration.',
        },
        {
            'label': 'Services',
            'heading': 'From the first idea to the final detail.',
            'body': 'Strategy, visual identity, and digital products. We help ambitious teams find their voice and bring it to life.',
        },
        {
            'label': 'Work',
            'heading': 'Ideas made tangible.',
            'body': 'A selection of identities, interfaces, and experiments. Each project starts with a question and ends with something worth using.',
        },
        {
            'label': 'Contact',
            'heading': 'Let’s make something that matters.',
            'body': 'Have a project in mind? Start a conversation with your team and turn the next good idea into a considered experience.',
        },
    ],
}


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
    data = {**DEFAULTS, **{k: v for k, v in params.items() if k != 'lang'}}
    for key in ('title', 'subtitle'):
        if not isinstance(data[key], str) or not 1 <= len(data[key].strip()) <= 180:
            raise ValueError(key + ' must be text of 1–180 characters')
    for key in ('accent', 'bg'):
        if not isinstance(data[key], str) or not re.fullmatch(r'#[0-9a-fA-F]{3}(?:[0-9a-fA-F]{3})?', data[key]):
            raise ValueError(key + ' must be a 3- or 6-digit hex color')
    if isinstance(data['duration'], bool) or not isinstance(data['duration'], int) or not 0 <= data['duration'] <= 2000:
        raise ValueError('duration must be an integer from 0 to 2000')
    items = data['items']
    if not isinstance(items, list) or not 2 <= len(items) <= 8:
        raise ValueError('items must contain 2–8 sections')
    for item in items:
        if not isinstance(item, dict) or set(item) != {'label', 'heading', 'body'}:
            raise ValueError('Each item must contain label, heading, and body')
        for key, maximum in [('label', 24), ('heading', 120), ('body', 400)]:
            if not isinstance(item[key], str) or not 1 <= len(item[key].strip()) <= maximum:
                raise ValueError(key + ' exceeds its text limit')
    replacements = {key: html.escape(data[key], quote=True) for key in ('title', 'subtitle', 'accent', 'bg')}
    replacements['htmlLang'] = 'zh-CN' if lang == 'zh' else 'en'
    replacements['htmlLangAttr'] = f'data-skill-lang="{lang}"' if lang else ''
    replacements['titleCustomAttr'] = 'data-skill-custom-text="1"' if 'title' in params else ''
    replacements['subtitleCustomAttr'] = 'data-skill-custom-text="1"' if 'subtitle' in params else ''
    config = {
        **data,
        'customTitle': 'title' in params,
        'customSubtitle': 'subtitle' in params,
        'customItems': 'items' in params,
    }
    replacements['config'] = json.dumps(config, ensure_ascii=True).replace('<', '\\u003c').replace('>', '\\u003e').replace('&', '\\u0026')
    tpl = (ROOT / 'templates/index.template.html').read_text(encoding='utf-8')
    tpl = re.sub(
        r'[ \t]*\{\{([a-zA-Z0-9_]+Attr)\}\}',
        lambda m: (' ' + replacements[m[1]]) if replacements[m[1]] else '',
        tpl,
    )
    return re.sub(r'\{\{([a-zA-Z0-9_]+)\}\}', lambda m: replacements[m[1]], tpl)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('-o', '--output', required=True, type=Path)
    parser.add_argument('-p', '--params', type=Path, help='JSON configuration file')
    for key in ('title', 'subtitle', 'accent', 'bg'):
        parser.add_argument('--' + key)
    parser.add_argument('--duration', type=int)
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
