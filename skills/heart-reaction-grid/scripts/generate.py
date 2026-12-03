#!/usr/bin/env python3
"""Generate a bilingual, offline like-button interaction demonstration."""
import argparse
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULTS = {
    'title': 'One click. Clear feedback.',
    'subtitle': 'Like a card, then click again to undo. Each action updates its count and the total. The separate preview demonstrates motion only.',
    'label': 'Like button feedback',
    'accent': '#ff527b',
    'stagger': 420,
}
ZH_DEFAULTS = {
    'title': '点一下，让反馈更明确。',
    'subtitle': '点击卡片下方的按钮点赞，再点一次取消。每次操作都会更新当前卡片和总计；独立试播只展示动效。',
    'label': '点赞反馈动效',
}
TEXT_LIMITS = [('title', 100), ('subtitle', 300), ('label', 24)]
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
    base = {**DEFAULTS, **(ZH_DEFAULTS if lang == 'zh' else {})}
    custom = {}
    values = {}
    custom_fields = set()
    for key, maximum in TEXT_LIMITS:
        if key in params and params[key] is not None:
            raw = params[key]
            if not isinstance(raw, str):
                raise ValueError(f'{key} must be text')
            trimmed = raw.strip()
            if not 1 <= len(trimmed) <= maximum:
                raise ValueError(f'{key} requires 1–{maximum} characters')
            is_custom = trimmed not in (DEFAULTS[key], ZH_DEFAULTS[key])
            custom[key] = trimmed if is_custom else None
            if is_custom:
                custom_fields.add(key)
            values[key] = trimmed
        else:
            custom[key] = None
            values[key] = base[key]
    accent = params.get('accent', DEFAULTS['accent'])
    if not isinstance(accent, str) or not HEX_RE.fullmatch(accent):
        raise ValueError('accent must be a 3- or 6-digit hex color')
    stagger = params.get('stagger', DEFAULTS['stagger'])
    if isinstance(stagger, bool) or not isinstance(stagger, int) or not 150 <= stagger <= 2000:
        raise ValueError('stagger must be an integer between 150 and 2000 milliseconds')
    repl = {key: html.escape(str(values[key]), quote=True) for key in ('title', 'subtitle', 'label')}
    repl['accent'] = accent
    repl['config'] = (
        json.dumps({'custom': custom, 'stagger': stagger}, ensure_ascii=True)
        .replace('<', '\\u003c')
        .replace('>', '\\u003e')
        .replace('&', '\\u0026')
    )
    template = (ROOT / 'templates/index.template.html').read_text(encoding='utf-8')
    rendered = re.sub(r'\{\{(title|subtitle|label|accent|config)\}\}', lambda m: repl[m[1]], template)
    return apply_lang_and_custom(rendered, lang, custom_fields)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('-o', '--output', required=True, type=Path)
    parser.add_argument('-p', '--params', type=Path, help='JSON configuration file')
    parser.add_argument('--lang', choices=['en', 'zh'], default=None, help='Pin output language (en or zh)')
    for key in ('title', 'subtitle', 'label', 'accent'):
        parser.add_argument('--' + key, default=None)
    parser.add_argument('--stagger', type=int, default=None, help='Preview phase delay in milliseconds, 150–2000')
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
