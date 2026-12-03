#!/usr/bin/env python3
"""Generate a standalone offline interactive page (Python 3.10+)."""
import argparse, html, json, math, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULTS = {
    'title': 'Small things, worth keeping.',
    'subtitle': 'Make a tiny receipt for a lovely day. Scrunch it, smooth it, keep it.',
    'accent': '#47765d',
    'bg': '#f4f1e9',
}
PRICE_RE = re.compile(r'^\d{1,4}(?:\.\d{1,2})?$')


def validate_items(items):
    if not isinstance(items, list) or not 1 <= len(items) <= 5:
        raise ValueError('items must contain 1 to 5 entries')
    cleaned = []
    for item in items:
        if not isinstance(item, dict) or not {'name', 'price'}.issubset(item) or set(item) - {'name', 'price'}:
            raise ValueError('Each item must contain name and price')
        name = item['name']
        if not isinstance(name, str) or not 1 <= len(name.strip()) <= 32:
            raise ValueError('item.name must be 1–32 characters')
        price = item['price']
        if isinstance(price, bool):
            raise ValueError('item.price must be a number or numeric string')
        if isinstance(price, (int, float)):
            if not math.isfinite(price) or not 0 <= price <= 9999.99:
                raise ValueError('item.price must be between 0 and 9999.99')
            price_str = f'{price:.2f}'
        elif isinstance(price, str) and PRICE_RE.fullmatch(price.strip()):
            parts = price.strip().split('.')
            price_str = f'{int(parts[0])}.{(parts[1] if len(parts) > 1 else "").ljust(2, "0")}'
        else:
            raise ValueError('item.price must be 0 to 9999.99 with up to two decimals')
        cleaned.append({'name': name.strip(), 'price': price_str})
    return cleaned


def render(params):
    if not isinstance(params, dict):
        raise ValueError('Configuration must be an object')
    allowed = set(DEFAULTS) | {'lang', 'storeName', 'currency', 'stamp', 'items'}
    if set(params) - allowed:
        raise ValueError('Unknown parameters: ' + ', '.join(sorted(set(params) - allowed)))
    lang = params.get('lang')
    if lang is not None and lang not in ('en', 'zh'):
        raise ValueError('lang must be en or zh')
    data = {**DEFAULTS, **{k: v for k, v in params.items() if k in DEFAULTS}}
    for key in ('title', 'subtitle'):
        if not isinstance(data[key], str) or not data[key].strip():
            raise ValueError(key + ' must be nonempty text')
    for key in ('accent', 'bg'):
        if not isinstance(data[key], str) or not re.fullmatch(r'#[0-9a-fA-F]{3}(?:[0-9a-fA-F]{3})?', data[key]):
            raise ValueError(key + ' must be a 3- or 6-digit hex color')
    store_name = params.get('storeName')
    if store_name is not None:
        if not isinstance(store_name, str) or not 1 <= len(store_name.strip()) <= 40:
            raise ValueError('storeName must be 1–40 characters')
        store_name = store_name.strip()
    currency = params.get('currency')
    if currency is not None:
        if not isinstance(currency, str) or not 1 <= len(currency.strip()) <= 6:
            raise ValueError('currency must be 1–6 characters')
        currency = currency.strip()
    stamp = params.get('stamp')
    if stamp is not None:
        if not isinstance(stamp, str) or not 1 <= len(stamp.strip()) <= 32:
            raise ValueError('stamp must be 1–32 characters')
        stamp = stamp.strip()
    items = validate_items(params['items']) if 'items' in params else None

    values = {key: html.escape(value, quote=True) for key, value in data.items()}
    values['htmlLang'] = 'zh-CN' if lang == 'zh' else 'en'
    values['htmlLangAttr'] = f'data-skill-lang="{lang}"' if lang else ''
    values['titleCustomAttr'] = 'data-skill-custom-text="1"' if 'title' in params else ''
    values['subtitleCustomAttr'] = 'data-skill-custom-text="1"' if 'subtitle' in params else ''
    config = {
        'accent': data['accent'],
        'storeName': store_name,
        'currency': currency,
        'stamp': stamp,
        'items': items,
    }
    values['config'] = (
        json.dumps(config, ensure_ascii=True)
        .replace('<', '\\u003c')
        .replace('>', '\\u003e')
        .replace('&', '\\u0026')
    )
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
    parser.add_argument('--store-name', dest='storeName')
    parser.add_argument('--currency')
    parser.add_argument('--stamp')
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
