#!/usr/bin/env python3
"""Generate a self-contained interactive HTML document."""
import argparse
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULTS = {
    'title': 'A little button. More possibilities.',
    'subtitle': 'Three quick actions, one quiet home. A wallet interaction with room to breathe.',
    'accent': '#202428',
    'bg': '#e9ecee',
    'actions': ['Receive', 'Send', 'Swap'],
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


def parse_actions_cli(raw: str) -> list[str]:
    text = raw.strip()
    if text.startswith('['):
        parsed = json.loads(text)
        if not isinstance(parsed, list):
            raise ValueError('actions must be a list of three labels')
        return parsed
    return [part.strip() for part in text.split(',')]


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
    for key in TEXT_KEYS:
        if not isinstance(data[key], str) or not 1 <= len(data[key].strip()) <= 180:
            raise ValueError(key + ' must be text of 1–180 characters')
    for key in COLOR_KEYS:
        if not isinstance(data[key], str) or not HEX_RE.fullmatch(data[key]):
            raise ValueError(key + ' must be a 3- or 6-digit hex color')
    actions = data['actions']
    if not isinstance(actions, list) or len(actions) != 3 or any(not isinstance(x, str) or not 1 <= len(x.strip()) <= 24 for x in actions):
        raise ValueError('actions must contain exactly three labels, each 1–24 characters')
    custom_fields = {k for k in TEXT_KEYS if k in params and params[k] != DEFAULTS[k]}
    data['customActions'] = 'actions' in params and actions != DEFAULTS['actions']
    replacements = {key: html.escape(data[key], quote=True) for key in ('title', 'subtitle', 'accent', 'bg')}
    replacements['config'] = (
        json.dumps(data, ensure_ascii=True)
        .replace('<', '\\u003c')
        .replace('>', '\\u003e')
        .replace('&', '\\u0026')
    )
    template = (ROOT / 'templates/index.template.html').read_text(encoding='utf-8')
    rendered = re.sub(r'\{\{([a-z]+)\}\}', lambda m: replacements[m[1]], template)
    return apply_lang_and_custom(rendered, lang, custom_fields)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('-o', '--output', required=True, type=Path)
    parser.add_argument('-p', '--params', type=Path, help='JSON configuration file')
    parser.add_argument('--lang', choices=['en', 'zh'], default=None, help='Pin output language (en or zh)')
    for key in ('title', 'subtitle', 'accent', 'bg'):
        parser.add_argument('--' + key)
    parser.add_argument('--actions', help='Three action labels separated by commas or as a JSON array')
    args = parser.parse_args()
    try:
        params = json.loads(args.params.read_text(encoding='utf-8')) if args.params else {}
        if not isinstance(params, dict):
            raise ValueError('Configuration must be an object')
        for k, v in vars(args).items():
            if k in ('output', 'params') or v is None:
                continue
            params[k] = parse_actions_cli(v) if k == 'actions' else v
        output = render(params)
    except (ValueError, OSError) as error:
        parser.error(str(error))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(output, encoding='utf-8')
    print(args.output)


if __name__ == '__main__':
    main()
