#!/usr/bin/env python3
"""Generate a self-contained interactive HTML study. Requires Python 3.10+."""
import argparse, html, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULTS = {
    'title': None,
    'accent': '#ff7948',
    'grid': 31,
    'phase': 44,
    'mode': 'spiral',
}
MODES = ('spiral', 'rings', 'wave', 'cycle')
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
        raise ValueError('Configuration must be an object')
    allowed = set(DEFAULTS) | {'lang'}
    unknown = set(params) - allowed
    if unknown:
        raise ValueError('Unknown parameters: ' + ', '.join(sorted(unknown)))
    lang = params.get('lang')
    if lang is not None and lang not in ('en', 'zh'):
        raise ValueError('lang must be en or zh')
    data = {**DEFAULTS, **{k: v for k, v in params.items() if k != 'lang'}}
    title = data['title']
    if title is not None:
        if not isinstance(title, str) or not 1 <= len(title.strip()) <= 300:
            raise ValueError('title requires 1–300 characters')
    accent = data['accent']
    if not isinstance(accent, str) or not HEX_RE.fullmatch(accent):
        raise ValueError('accent must be a 3- or 6-digit hex color')
    grid = data['grid']
    if isinstance(grid, bool) or not isinstance(grid, int) or not 17 <= grid <= 41:
        raise ValueError('grid must be an integer between 17 and 41')
    phase = data['phase']
    if isinstance(phase, bool) or not isinstance(phase, int) or not 0 <= phase <= 100:
        raise ValueError('phase must be an integer between 0 and 100')
    mode = data['mode']
    if mode not in MODES:
        raise ValueError('mode must be one of: ' + ', '.join(MODES))
    custom_fields = {'title'} if title is not None else set()
    default_title = '让秩序，转个弯。' if lang == 'zh' else 'Order, with a little twist.'
    config = (
        json.dumps({'title': title, 'accent': accent, 'grid': grid, 'phase': phase, 'mode': mode}, ensure_ascii=True)
        .replace('<', '\\u003c')
        .replace('>', '\\u003e')
        .replace('&', '\\u0026')
    )
    values = {
        'title': html.escape(default_title if title is None else title, quote=True),
        'accent': accent,
        'config': config,
    }
    template = (ROOT / 'templates/index.template.html').read_text(encoding='utf-8')
    rendered = re.sub(r'\{\{(title|accent|config)\}\}', lambda match: values[match[1]], template)
    return apply_lang_and_custom(rendered, lang, custom_fields)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('-o', '--output', required=True, type=Path)
    parser.add_argument('-p', '--params', type=Path, help='JSON configuration file')
    parser.add_argument('--lang', choices=['en', 'zh'], default=None, help='Pin output language (en or zh)')
    parser.add_argument('--title', default=None)
    parser.add_argument('--accent', default=None)
    parser.add_argument('--grid', type=int, default=None)
    parser.add_argument('--phase', type=int, default=None)
    parser.add_argument('--mode', choices=list(MODES), default=None)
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
