#!/usr/bin/env python3
"""Generate a standalone dark documentation navigation page."""
from __future__ import annotations

import argparse
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "templates" / "index.template.html"

ICONS = {
    "icon_doc": '<svg viewBox="0 0 24 24"><path d="M7 3.5h7l3 3V20.5H7z"/><path d="M14 3.5v3h3"/><path d="M9.5 12h5M9.5 15.5h5"/><circle cx="16.5" cy="8.5" r="1.2" fill="currentColor" stroke="none"/></svg>',
    "icon_rocket": '<svg viewBox="0 0 24 24"><path d="M12 3c3.5 2 5.5 5.2 5.5 9.2 0 1.4-.3 2.6-.8 3.8L12 21l-4.7-5c-.5-1.2-.8-2.4-.8-3.8C6.5 8.2 8.5 5 12 3z"/><circle cx="12" cy="11" r="1.6"/><path d="M8.2 16.2 5.5 19M15.8 16.2 18.5 19"/></svg>',
    "icon_arch": '<svg viewBox="0 0 24 24"><rect x="4" y="4" width="6" height="5" rx="1"/><rect x="14" y="4" width="6" height="5" rx="1"/><rect x="9" y="15" width="6" height="5" rx="1"/><path d="M7 9v3h10V9M12 12v3"/></svg>',
    "icon_star": '<svg viewBox="0 0 24 24"><path d="m12 4 2.1 4.4 4.9.6-3.6 3.4.9 4.8L12 15.2 7.7 17.2l.9-4.8L5 9l4.9-.6z"/></svg>',
    "icon_orbit": '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="2.2"/><ellipse cx="12" cy="12" rx="8" ry="3.6" transform="rotate(-25 12 12)"/><circle cx="18.2" cy="9.2" r="1.1" fill="currentColor" stroke="none"/></svg>',
    "icon_shield": '<svg viewBox="0 0 24 24"><path d="M12 3.5 19 6.2v5.3c0 4.4-2.9 7.4-7 8.8-4.1-1.4-7-4.4-7-8.8V6.2z"/><path d="m9.2 12 1.9 1.9 3.8-3.8"/></svg>',
    "icon_map": '<svg viewBox="0 0 24 24"><path d="m4.5 6.5 5-2 5 2 5-2v13l-5 2-5-2-5 2z"/><path d="M9.5 4.5v13M14.5 6.5v13"/></svg>',
    "icon_stack": '<svg viewBox="0 0 24 24"><path d="m4.5 9 7.5-3.5L19.5 9 12 12.5z"/><path d="m4.5 13 7.5 3.5L19.5 13"/><path d="m4.5 16.5 7.5 3.5 7.5-3.5"/></svg>',
    "icon_input": '<svg viewBox="0 0 24 24"><rect x="4" y="6.5" width="16" height="11" rx="1.5"/><path d="M8 12h4M14.5 10.5v3"/></svg>',
    "icon_game": '<svg viewBox="0 0 24 24"><rect x="3.5" y="8" width="17" height="9" rx="3"/><path d="M8 12.5h3M9.5 11v3"/><circle cx="15.2" cy="11.6" r="0.9" fill="currentColor" stroke="none"/><circle cx="17.2" cy="13.4" r="0.9" fill="currentColor" stroke="none"/></svg>',
    "icon_chev": '<svg viewBox="0 0 24 24"><path d="m9 6 6 6-6 6"/></svg>',
}

DEFAULT_TITLES = {
    "what": "What is Atlas?",
    "quickstart": "Quickstart",
    "architecture": "Architecture",
    "features": "Features",
    "fundamentals": "Fundamentals",
    "datasets": "Datasets",
    "edge": "Edge deployments",
    "limits": "Limits",
    "performance": "Performance",
    "optimize": "Optimize usage",
    "requirements": "Requirements",
    "semantic": "Semantic conventions",
    "glossary": "Glossary",
    "security": "Security",
    "roadmap": "Roadmap",
    "ref-arch": "Reference architectures",
    "methods": "Methods",
    "console": "Console",
    "console-home": "Console overview",
    "console-query": "Console query",
    "console-dash": "Dashboards",
    "console-stream": "Stream",
}

DEFAULT_BODIES = {
    "_default": "Replace this sample text with documentation for the selected page.",
    "what": "Explore the platform, follow the quickstart, and learn the core concepts.",
    "quickstart": "Get from zero to first query: create a dataset, send events, open the console.",
    "fundamentals": "Core concepts that underpin ingest, storage, and query behavior.",
    "edge": "Run collectors closer to your traffic edge for lower latency and regional buffering.",
    "limits": "Rate limits, retention windows, and plan ceilings that shape how you design pipelines.",
    "performance": "Guidance for query shape, indexing hints, and ingest batching.",
}

DEFAULTS = {
    "title": "Dark documentation navigation",
    "brandName": "Atlas",
    "brandDocs": "Docs",
    "bg": "#090b10",
    "surface": "#151a24",
    "hover": "#10151f",
    "text": "#f3f5fa",
    "muted": "#98a3b8",
    "section": "#7c88a1",
    "accent": "#10b981",
    "border": "#1d2432",
    "tree": "#334056",
    "sidebarWidth": "280px",
    "fontFamily": 'Inter, ui-sans-serif, system-ui, -apple-system, "Segoe UI", Roboto, Helvetica, Arial, sans-serif',
    "transitionMs": "220",
    "activeId": "what",
    "intro": "Explore the platform, follow the quickstart, and learn the core concepts.",
}

COLOR_KEYS = {"bg", "surface", "hover", "text", "muted", "section", "accent", "border", "tree"}
TEXT_KEYS = {"title", "brandName", "brandDocs", "intro"}
ID_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}")


def apply_lang_and_custom(markup: str, lang: str | None, custom_fields: set[str]) -> str:
    if lang == "zh":
        html_tag = '<html lang="zh-CN" data-skill-lang="zh">'
    elif lang == "en":
        html_tag = '<html lang="en" data-skill-lang="en">'
    else:
        html_tag = '<html lang="en">'
    markup = re.sub(r"<html\b[^>]*>", html_tag, markup, count=1)
    return re.sub(
        r'\s+data-skill-field="([a-zA-Z0-9_]+)"',
        lambda m: ' data-skill-custom-text="1"' if m.group(1) in custom_fields else "",
        markup,
    )


def build_custom_sidebar(sections: list) -> tuple[str, dict[str, str], str]:
    if not isinstance(sections, list) or not sections:
        raise ValueError("sections must be a non-empty list")
    parts: list[str] = []
    titles: dict[str, str] = {}
    first_id: str | None = None
    for sec_idx, sec in enumerate(sections):
        if not isinstance(sec, dict):
            raise ValueError("Each section must be an object")
        sec_label = sec.get("label")
        if not isinstance(sec_label, str) or not sec_label.strip():
            raise ValueError("Each section requires a non-empty label")
        sec_id = sec.get("id") or f"section-{sec_idx + 1}"
        if not isinstance(sec_id, str) or not ID_RE.fullmatch(sec_id):
            raise ValueError("Invalid section id")
        items = sec.get("items")
        if not isinstance(items, list) or not items:
            raise ValueError("Each section requires a non-empty items list")
        li_parts: list[str] = []
        for item in items:
            if not isinstance(item, dict):
                raise ValueError("Each nav item must be an object")
            item_id = item.get("id")
            item_label = item.get("label")
            if not isinstance(item_id, str) or not ID_RE.fullmatch(item_id):
                raise ValueError("Invalid nav item id")
            if item_id in titles:
                raise ValueError(f"Duplicate nav item id: {item_id}")
            if not isinstance(item_label, str) or not item_label.strip():
                raise ValueError(f"Nav item {item_id} requires a non-empty label")
            icon_key = "icon_" + str(item.get("icon") or "doc")
            icon_svg = ICONS.get(icon_key, ICONS["icon_doc"])
            titles[item_id] = item_label
            if first_id is None:
                first_id = item_id
            children = item.get("children")
            if children is not None:
                if not isinstance(children, list) or not children:
                    raise ValueError(f"children for {item_id} must be a non-empty list")
                child_btns: list[str] = []
                for child in children:
                    if not isinstance(child, dict):
                        raise ValueError("Each child nav item must be an object")
                    cid = child.get("id")
                    clabel = child.get("label")
                    if not isinstance(cid, str) or not ID_RE.fullmatch(cid):
                        raise ValueError("Invalid child nav item id")
                    if cid in titles:
                        raise ValueError(f"Duplicate nav item id: {cid}")
                    if not isinstance(clabel, str) or not clabel.strip():
                        raise ValueError(f"Child item {cid} requires a non-empty label")
                    titles[cid] = clabel
                    child_btns.append(
                        f'<button class="sub-btn" data-id="{html.escape(cid, quote=True)}" data-skill-custom-text="1">'
                        f'{html.escape(clabel, quote=True)}</button>'
                    )
                sub_id = f"sub-{html.escape(item_id, quote=True)}"
                li_parts.append(
                    f'<li class="nav-item">'
                    f'<button class="nav-btn expandable" data-id="{html.escape(item_id, quote=True)}" '
                    f'aria-expanded="false" aria-controls="{sub_id}">'
                    f'<span class="ico">{icon_svg}</span>'
                    f'<span class="label" data-skill-custom-text="1">{html.escape(item_label, quote=True)}</span>'
                    f'<span class="chev" aria-hidden="true">{ICONS["icon_chev"]}</span>'
                    f'</button>'
                    f'<ul class="sub" id="{sub_id}" inert><li><div class="sub-wrap">{"".join(child_btns)}</div></li></ul>'
                    f"</li>"
                )
            else:
                li_parts.append(
                    f'<li class="nav-item">'
                    f'<button class="nav-btn" data-id="{html.escape(item_id, quote=True)}">'
                    f'<span class="ico">{icon_svg}</span>'
                    f'<span class="label" data-skill-custom-text="1">{html.escape(item_label, quote=True)}</span>'
                    f"</button></li>"
                )
        parts.append(
            f'<div class="section" data-section="{html.escape(sec_id, quote=True)}">'
            f'<div class="section-label" data-skill-custom-text="1">{html.escape(sec_label, quote=True)}</div>'
            f'<ul class="nav">{"".join(li_parts)}</ul></div>'
        )
    assert first_id is not None
    return "".join(parts), titles, first_id


def render(params: dict) -> str:
    if not isinstance(params, dict):
        raise ValueError("params must be a JSON object")
    allowed = set(DEFAULTS) | {"lang", "sections", "pages"}
    unknown = set(params) - allowed
    if unknown:
        raise ValueError(f"Unknown parameters: {', '.join(sorted(unknown))}")
    lang = params.get("lang")
    if lang is not None and lang not in ("en", "zh"):
        raise ValueError("lang must be en or zh")
    custom_sections = params.get("sections")
    custom_pages = params.get("pages")
    data = {**DEFAULTS, **{k: v for k, v in params.items() if k in DEFAULTS}}
    for key in TEXT_KEYS:
        if not isinstance(data[key], str) or not data[key].strip():
            raise ValueError(f"{key} must be non-empty text")
    for key in COLOR_KEYS:
        if not isinstance(data[key], str) or not re.fullmatch(r"#[0-9a-fA-F]{3}(?:[0-9a-fA-F]{3})?", data[key]):
            raise ValueError(f"{key} must be a 3- or 6-digit hex color")
    if not isinstance(data["sidebarWidth"], str) or not re.fullmatch(r"(?:2[4-9][0-9]|3[0-9]{2}|400)px", data["sidebarWidth"]):
        raise ValueError("sidebarWidth must be between 240px and 400px (include px unit)")
    if isinstance(data["transitionMs"], bool) or not re.fullmatch(r"(?:0|[1-9][0-9]{0,3})", str(data["transitionMs"])) or int(data["transitionMs"]) > 2000:
        raise ValueError("transitionMs must be an integer from 0 to 2000")
    if not isinstance(data["fontFamily"], str) or not re.fullmatch(r"[a-zA-Z0-9 ,\\\"'_-]+", data["fontFamily"]):
        raise ValueError("fontFamily must be a plain CSS font-family list")

    custom_sidebar_html: str | None = None
    custom_title_ids: set[str] = set()
    custom_body_ids: set[str] = set()
    if custom_sections is not None:
        custom_sidebar_html, titles, first_id = build_custom_sidebar(custom_sections)
        bodies: dict[str, str] = {"_default": DEFAULT_BODIES["_default"]}
        custom_title_ids.update(titles.keys())
        if "activeId" not in params:
            data["activeId"] = first_id
    else:
        titles = {**DEFAULT_TITLES, "what": f"What is {data['brandName']}?"}
        bodies = {**DEFAULT_BODIES, "what": data["intro"]}
        if "intro" in params and params["intro"] != DEFAULTS["intro"]:
            custom_body_ids.add("what")

    if custom_pages is not None:
        if not isinstance(custom_pages, dict):
            raise ValueError("pages must be an object mapping page id to content")
        for pid, entry in custom_pages.items():
            if not isinstance(pid, str) or pid not in titles:
                raise ValueError(f"pages references unknown navigation id: {pid}")
            if isinstance(entry, str):
                if not entry.strip():
                    raise ValueError(f"pages[{pid}] must be non-empty text")
                bodies[pid] = entry
                custom_body_ids.add(pid)
            elif isinstance(entry, dict):
                if "title" in entry:
                    if not isinstance(entry["title"], str) or not entry["title"].strip():
                        raise ValueError(f"pages[{pid}].title must be non-empty text")
                    titles[pid] = entry["title"]
                    custom_title_ids.add(pid)
                if "body" in entry:
                    if not isinstance(entry["body"], str) or not entry["body"].strip():
                        raise ValueError(f"pages[{pid}].body must be non-empty text")
                    bodies[pid] = entry["body"]
                    custom_body_ids.add(pid)
            else:
                raise ValueError(f"pages[{pid}] must be a string or object with title/body")

    if not isinstance(data["activeId"], str) or data["activeId"] not in titles:
        raise ValueError("activeId must identify an existing navigation item")

    custom_fields = {k for k in TEXT_KEYS if k in params and params[k] != DEFAULTS[k]}

    # Text is escaped for HTML; JSON is protected against script-closing tags.
    def script_json(value):
        return json.dumps(value, ensure_ascii=True).replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")

    replacements = {
        **{key: html.escape(str(value), quote=True) if key in TEXT_KEYS else str(value) for key, value in data.items()},
        **ICONS,
        "titles_json": script_json(titles),
        "bodies_json": script_json(bodies),
        "custom_meta_json": script_json(
            {"titles": sorted(custom_title_ids), "bodies": sorted(custom_body_ids)}
        ),
    }
    template = TEMPLATE.read_text(encoding="utf-8")
    if custom_sidebar_html is not None:
        template = re.sub(
            r'(<aside\b[^>]*id="docs-sidebar"[^>]*>)[\s\S]*?(</aside>)',
            lambda m: m.group(1) + custom_sidebar_html + m.group(2),
            template,
            count=1,
        )
    # A single pass keeps user text containing {{tokens}} literal.
    rendered = re.sub(r"\{\{([a-zA-Z0-9_]+)\}\}", lambda match: replacements[match[1]], template)
    return apply_lang_and_custom(rendered, lang, custom_fields)


def main() -> None:
    ap = argparse.ArgumentParser(description="Render dark documentation navigation HTML")
    ap.add_argument("-p", "--params", type=Path, help="params.json")
    ap.add_argument("-o", "--output", type=Path, required=True)
    ap.add_argument("--lang", choices=["en", "zh"], default=None, help="Pin output language (en or zh)")
    ap.add_argument("--title")
    ap.add_argument("--brandName")
    ap.add_argument("--brandDocs")
    ap.add_argument("--accent")
    ap.add_argument("--bg")
    ap.add_argument("--surface")
    ap.add_argument("--activeId")
    ap.add_argument("--intro")
    ap.add_argument("--sidebarWidth")
    ap.add_argument("--transitionMs")
    args = ap.parse_args()
    params = {}
    try:
        if args.params:
            loaded = json.loads(args.params.read_text(encoding="utf-8"))
            if not isinstance(loaded, dict):
                raise ValueError("params must be a JSON object")
            params.update(loaded)
        for k in ("lang", "title", "brandName", "brandDocs", "accent", "bg", "surface", "activeId", "intro", "sidebarWidth", "transitionMs"):
            v = getattr(args, k)
            if v is not None:
                params[k] = v
        out = render(params)
    except (ValueError, OSError) as error:
        ap.error(str(error))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(out, encoding="utf-8")
    print(f"wrote {args.output} ({len(out)} bytes)")


if __name__ == "__main__":
    main()
