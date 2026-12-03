#!/usr/bin/env python3
"""Generate an offline, scroll-aware floating toolbar demonstration."""
from __future__ import annotations

import argparse
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / 'templates/index.template.html'
GLYPHS = ['camera', 'maps', 'weather', 'share', 'translate', 'wallet', 'mail', 'passwords', 'music', 'settings', 'photos', 'notes']
DEFAULT_APPS = [{'label': name.title(), 'glyph': name} for name in GLYPHS]
THEMES = {
    'light': {
        'bg': '#e2e6ee',
        'stage': '#ffffff',
        'text': '#0f172a',
        'muted': '#475569',
        'glass': 'rgba(255,255,255,0.68)',
        'glassBorder': 'rgba(255,255,255,0.75)',
        'shadow': '0 32px 72px rgba(15,23,42,0.22)',
    },
    'dark': {
        'bg': '#080a0f',
        'stage': '#10131a',
        'text': '#f4f6fa',
        'muted': '#9ba3b4',
        'glass': 'rgba(24,27,36,0.76)',
        'glassBorder': 'rgba(255,255,255,0.16)',
        'shadow': '0 32px 72px rgba(0,0,0,0.62)',
    },
}
DEFAULTS = {
    'title': 'Scroll-aware toolbar',
    'label': 'A floating glass toolbar that follows your scroll direction.',
    'accent': '#2f7dff',
    'theme': 'light',
    'hideThreshold': 8,
    'navHideMs': 320,
    'iconRadius': '28%',
    'apps': DEFAULT_APPS,
}


def render(params: dict) -> str:
    if not isinstance(params, dict):
        raise ValueError('params must be a JSON object')
    allowed = set(DEFAULTS) | {'bg', 'stage', 'text', 'muted', 'lang'}
    unknown = set(params) - allowed
    if unknown:
        raise ValueError(f"Unknown parameters: {', '.join(sorted(unknown))}")
    lang = params.get('lang')
    if lang is not None and lang not in ('en', 'zh'):
        raise ValueError('lang must be en or zh')
    theme = params.get('theme', 'light')
    if not isinstance(theme, str) or theme not in THEMES:
        raise ValueError('theme must be light or dark')
    data = {**DEFAULTS, **THEMES[theme], **{k: v for k, v in params.items() if k != 'lang'}}
    for key in ('title', 'label'):
        if not isinstance(data[key], str) or not data[key].strip():
            raise ValueError(f'{key} must be non-empty text')
    for key in ('accent', 'bg', 'stage', 'text', 'muted'):
        if not isinstance(data[key], str) or not re.fullmatch(r'#[0-9a-fA-F]{3}(?:[0-9a-fA-F]{3})?', data[key]):
            raise ValueError(f'{key} must be a 3- or 6-digit hex color')
    for key, minimum, maximum in [('hideThreshold', 1, 100), ('navHideMs', 0, 2000)]:
        raw = data[key]
        if isinstance(raw, bool):
            raise ValueError(f'{key} must be an integer from {minimum} to {maximum}')
        value = str(raw)
        if not re.fullmatch(r'0|[1-9][0-9]*', value) or not minimum <= int(value) <= maximum:
            raise ValueError(f'{key} must be an integer from {minimum} to {maximum}')
        data[key] = int(value)
    if not isinstance(data['iconRadius'], str) or not re.fullmatch(r'(?:[0-9]|[1-4][0-9]|50)%', data['iconRadius']):
        raise ValueError('iconRadius must be an integer percentage from 0% to 50%')
    apps = data['apps']
    if not isinstance(apps, list) or not 1 <= len(apps) <= 60:
        raise ValueError('apps must contain 1 to 60 entries')
    for app in apps:
        if not isinstance(app, dict) or set(app) != {'label', 'glyph'}:
            raise ValueError('Each app needs exactly label and glyph')
        if not isinstance(app['label'], str) or not app['label'].strip() or len(app['label']) > 100:
            raise ValueError('App labels must contain 1 to 100 characters')
        if not isinstance(app['glyph'], str) or app['glyph'] not in GLYPHS:
            raise ValueError('App glyph must name a bundled icon')
    replacements = {
        key: html.escape(str(value), quote=True) if key in ('title', 'label') else str(value)
        for key, value in data.items()
        if key != 'apps'
    }
    replacements['themeClass'] = 'theme-' + theme
    replacements['htmlLang'] = 'zh-CN' if lang == 'zh' else 'en'
    replacements['htmlLangAttr'] = f'data-skill-lang="{lang}"' if lang else ''
    replacements['titleCustomAttr'] = 'data-skill-custom-text="1"' if 'title' in params else ''
    replacements['labelCustomAttr'] = 'data-skill-custom-text="1"' if 'label' in params else ''
    replacements['appsCustomAttr'] = 'data-skill-custom-text="1"' if 'apps' in params else ''
    replacements['appsJson'] = json.dumps(apps, ensure_ascii=True).replace('<', '\\u003c').replace('>', '\\u003e').replace('&', '\\u0026')
    tpl = TEMPLATE.read_text(encoding='utf-8')
    tpl = re.sub(
        r'[ \t]*\{\{([a-zA-Z0-9_]+Attr)\}\}',
        lambda m: (' ' + replacements[m[1]]) if replacements[m[1]] else '',
        tpl,
    )
    return re.sub(r'\{\{([a-zA-Z0-9_]+)\}\}', lambda match: replacements[match[1]], tpl)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('-o', '--output', required=True, type=Path)
    parser.add_argument('-p', '--params', type=Path, help='JSON configuration; CLI flags override it')
    for key in ('title', 'label', 'accent', 'theme', 'hideThreshold', 'navHideMs', 'bg', 'stage', 'text', 'muted', 'iconRadius'):
        parser.add_argument('--' + key)
    parser.add_argument('--lang', choices=['en', 'zh'])
    args = parser.parse_args()
    try:
        params = json.loads(args.params.read_text(encoding='utf-8')) if args.params else {}
        if not isinstance(params, dict):
            raise ValueError('params must be a JSON object')
        params.update({key: value for key, value in vars(args).items() if key not in ('output', 'params') and value is not None})
        output = render(params)
    except (ValueError, OSError) as error:
        parser.error(str(error))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(output, encoding='utf-8')
    print(f'Generated {args.output}')


if __name__ == '__main__':
    main()
