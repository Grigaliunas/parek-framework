#!/usr/bin/env python3
"""Build a searchable static HTML handbook from Markdown sources (stdlib only)."""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

CHAPTERS: list[tuple[str, Path]] = [
    ("01-document-control", ROOT / "front-matter" / "01-document-control.md"),
    ("02-executive-summary", ROOT / "front-matter" / "02-executive-summary.md"),
    ("03-purpose-scope", ROOT / "front-matter" / "03-purpose-scope.md"),
    ("04-regulatory-context", ROOT / "front-matter" / "04-regulatory-context.md"),
    ("05-quantum-threat-landscape", ROOT / "part1" / "05-quantum-threat-landscape.md"),
    ("06-pqc-methodology", ROOT / "part1" / "06-pqc-methodology.md"),
    ("07-framework-overview", ROOT / "part1" / "07-framework-overview.md"),
    ("08-inventory", ROOT / "part2" / "08-inventory.md"),
    ("09-risk-assessment", ROOT / "part2" / "09-risk-assessment.md"),
    ("10-roadmap", ROOT / "part2" / "10-roadmap.md"),
    ("11-execution", ROOT / "part2" / "11-execution.md"),
    ("12-key-governance", ROOT / "part2" / "12-key-governance.md"),
    ("13-supply-chain", ROOT / "part3" / "13-supply-chain.md"),
    ("14-raci", ROOT / "part3" / "14-raci.md"),
    ("15-kpis", ROOT / "part3" / "15-kpis.md"),
    ("16-reference-architectures", ROOT / "part3" / "16-reference-architectures.md"),
    ("17-glossary", ROOT / "part3" / "17-glossary.md"),
    ("18-templates", ROOT / "part3" / "18-templates.md"),
    ("19-appendices", ROOT / "part3" / "19-appendices.md"),
    ("20-references", ROOT / "part3" / "20-references.md"),
    ("worked-example", ROOT / "examples" / "worked-example.md"),
    ("positioning", ROOT / "docs" / "positioning.md"),
    ("lt-santrauka", ROOT / "docs" / "lt" / "README.md"),
    ("lt-zodynelis", ROOT / "docs" / "lt" / "zodynelis.md"),
]


@dataclass
class Chapter:
    slug: str
    source: Path
    title: str
    body_md: str
    html_body: str
    plain_text: str


def strip_yaml_front_matter(text: str) -> str:
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            return text[end + 4 :].lstrip("\n")
    return text


def extract_title(md: str, fallback: str) -> str:
    for line in md.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return fallback


def slugify(text: str) -> str:
    text = text.lower().strip()
    text = re.sub(r"[^\w\s-]", "", text, flags=re.UNICODE)
    text = re.sub(r"[\s_]+", "-", text)
    return text.strip("-") or "section"


def inline_format(text: str) -> str:
    """Escape HTML, then apply a small set of Markdown inline patterns."""

    def code_repl(match: re.Match[str]) -> str:
        return f"<code>{html.escape(match.group(1), quote=True)}</code>"

    parts: list[str] = []
    last = 0
    for match in re.finditer(r"`([^`]+)`", text):
        parts.append(html.escape(text[last : match.start()], quote=False))
        parts.append(code_repl(match))
        last = match.end()
    parts.append(html.escape(text[last:], quote=False))
    escaped = "".join(parts)

    def link_repl(match: re.Match[str]) -> str:
        label = match.group(1)
        href = match.group(2).strip()
        if href.startswith("<") and href.endswith(">"):
            href = href[1:-1]
        safe_href = html.escape(href, quote=True)
        return f'<a href="{safe_href}">{label}</a>'

    escaped = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link_repl, escaped)
    escaped = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", escaped)
    escaped = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", escaped)
    return escaped


def is_table_separator(line: str) -> bool:
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    if not cells:
        return False
    return all(re.fullmatch(r":?-{3,}:?", c or "") for c in cells)


def parse_table(lines: list[str], start: int) -> tuple[str, int]:
    rows: list[list[str]] = []
    i = start
    while i < len(lines) and lines[i].strip().startswith("|"):
        row = [c.strip() for c in lines[i].strip().strip("|").split("|")]
        rows.append(row)
        i += 1
    if len(rows) < 2 or not is_table_separator(lines[start + 1] if start + 1 < len(lines) else ""):
        # Not a valid GFM table — fall back to paragraph of the first line.
        return f"<p>{inline_format(lines[start])}</p>", start + 1

    header = rows[0]
    body = rows[2:]
    thead = "".join(f"<th>{inline_format(c)}</th>" for c in header)
    tbody_parts: list[str] = []
    for row in body:
        # Pad / trim to header width
        padded = (row + [""] * len(header))[: len(header)]
        tbody_parts.append(
            "<tr>" + "".join(f"<td>{inline_format(c)}</td>" for c in padded) + "</tr>"
        )
    table = (
        '<div class="table-wrap"><table>'
        f"<thead><tr>{thead}</tr></thead>"
        f"<tbody>{''.join(tbody_parts)}</tbody>"
        "</table></div>"
    )
    return table, i


def markdown_to_html(md: str) -> tuple[str, str]:
    """Return (html, plain_text_for_search)."""
    lines = md.splitlines()
    out: list[str] = []
    plain_chunks: list[str] = []
    i = 0
    in_code = False
    code_lang = ""
    code_buf: list[str] = []

    while i < len(lines):
        line = lines[i]

        if line.strip().startswith("```"):
            fence = line.strip()
            if not in_code:
                in_code = True
                code_lang = fence[3:].strip()
                code_buf = []
            else:
                in_code = False
                code = "\n".join(code_buf)
                lang_attr = (
                    f' class="language-{html.escape(code_lang, quote=True)}"'
                    if code_lang
                    else ""
                )
                out.append(
                    f"<pre><code{lang_attr}>{html.escape(code, quote=False)}</code></pre>"
                )
                plain_chunks.append(code)
                code_buf = []
            i += 1
            continue

        if in_code:
            code_buf.append(line)
            i += 1
            continue

        if not line.strip():
            i += 1
            continue

        if line.strip().startswith("|") and i + 1 < len(lines) and is_table_separator(lines[i + 1]):
            table_html, next_i = parse_table(lines, i)
            out.append(table_html)
            # plain text from table cells
            for j in range(i, next_i):
                plain_chunks.append(lines[j].replace("|", " "))
            i = next_i
            continue

        heading = re.match(r"^(#{1,6})\s+(.*)$", line)
        if heading:
            level = len(heading.group(1))
            title = heading.group(2).strip()
            hid = html.escape(slugify(title), quote=True)
            out.append(
                f'<h{level} id="{hid}">{inline_format(title)}</h{level}>'
            )
            plain_chunks.append(title)
            i += 1
            continue

        if re.match(r"^>\s?", line):
            quote_lines: list[str] = []
            while i < len(lines) and re.match(r"^>\s?", lines[i]):
                quote_lines.append(re.sub(r"^>\s?", "", lines[i]))
                i += 1
            body = " ".join(quote_lines)
            out.append(f"<blockquote><p>{inline_format(body)}</p></blockquote>")
            plain_chunks.append(body)
            continue

        if re.match(r"^([-*_] *){3,}$", line.strip()):
            out.append("<hr>")
            i += 1
            continue

        unordered = re.match(r"^(\s*)[-*+]\s+(.*)$", line)
        ordered = re.match(r"^(\s*)\d+\.\s+(.*)$", line)
        if unordered or ordered:
            ordered_list = bool(ordered)
            tag = "ol" if ordered_list else "ul"
            items: list[str] = []
            while i < len(lines):
                m = (
                    re.match(r"^(\s*)\d+\.\s+(.*)$", lines[i])
                    if ordered_list
                    else re.match(r"^(\s*)[-*+]\s+(.*)$", lines[i])
                )
                if not m:
                    break
                items.append(f"<li>{inline_format(m.group(2))}</li>")
                plain_chunks.append(m.group(2))
                i += 1
            out.append(f"<{tag}>{''.join(items)}</{tag}>")
            continue

        # Paragraph: consume consecutive non-blank, non-special lines
        para: list[str] = [line]
        i += 1
        while i < len(lines):
            nxt = lines[i]
            if not nxt.strip():
                break
            if nxt.strip().startswith("```"):
                break
            if re.match(r"^#{1,6}\s+", nxt):
                break
            if re.match(r"^>\s?", nxt):
                break
            if nxt.strip().startswith("|"):
                break
            if re.match(r"^(\s*)[-*+]\s+", nxt) or re.match(r"^(\s*)\d+\.\s+", nxt):
                break
            if re.match(r"^([-*_] *){3,}$", nxt.strip()):
                break
            para.append(nxt)
            i += 1
        text = " ".join(p.strip() for p in para)
        out.append(f"<p>{inline_format(text)}</p>")
        plain_chunks.append(text)

    if in_code and code_buf:
        # Unclosed fence — still emit escaped
        out.append(f"<pre><code>{html.escape(chr(10).join(code_buf), quote=False)}</code></pre>")
        plain_chunks.append("\n".join(code_buf))

    plain = re.sub(r"\s+", " ", " ".join(plain_chunks)).strip()
    return "\n".join(out), plain


SITE_CSS = """
:root {
  color-scheme: light dark;
  --bg: #f4f7f6;
  --bg-elev: #ffffff;
  --ink: #1b2423;
  --muted: #5b6b68;
  --line: #d5e0dc;
  --accent: #0f6b5c;
  --accent-2: # Pan5b1a;
  --sidebar: #e8f0ed;
  --code-bg: #eef3f1;
  --shadow: 0 1px 0 rgba(27, 36, 35, 0.04);
  --radius: 10px;
  --font-sans: "Source Sans 3", "IBM Plex Sans", "Segoe UI", sans-serif;
  --font-display: "Source Serif 4", "Iowan Old Style", Georgia, serif;
  --font-mono: "IBM Plex Mono", "SFMono-Regular", Consolas, monospace;
  --max: 1100px;
}
@media (prefers-color-scheme: dark) {
  :root {
    --bg: #0f1413;
    --bg-elev: #171e1c;
    --ink: #e8efec;
    --muted: #a3b3ae;
    --line: #2a3532;
    --accent: #5dceb8;
    --accent-2: #c9a45c;
    --sidebar: #121918;
    --code-bg: #1c2623;
    --shadow: none;
  }
}
* { box-sizing: border-box; }
html { scroll-behavior: smooth; }
body {
  margin: 0;
  font-family: var(--font-sans);
  background:
    radial-gradient(1200px 600px at 10% -10%, rgba(15, 107, 92, 0.08), transparent 60%),
    radial-gradient(900px 500px at 100% 0%, rgba(194, 140, 26, 0.07), transparent 55%),
    var(--bg);
  color: var(--ink);
  line-height: 1.6;
}
a { color: var(--accent); text-decoration-thickness: 1px; text-underline-offset: 2px; }
a:hover { color: var(--accent-2); }
.layout {
  display: grid;
  grid-template-columns: minmax(240px, 300px) 1fr;
  min-height: 100vh;
}
.sidebar {
  position: sticky;
  top: 0;
  height: 100vh;
  overflow: auto;
  background: var(--sidebar);
  border-right: 1px solid var(--line);
  padding: 1.25rem 1rem 2rem;
}
.brand {
  font-family: var(--font-display);
  font-weight: 650;
  font-size: 1.35rem;
  letter-spacing: -0.02em;
  color: var(--ink);
  text-decoration: none;
  display: block;
  margin-bottom: 0.25rem;
}
.brand-sub {
  color: var(--muted);
  font-size: 0.85rem;
  margin-bottom: 1rem;
}
#search {
  width: 100%;
  padding: 0.65rem 0.75rem;
  border: 1px solid var(--line);
  border-radius: 8px;
  background: var(--bg-elev);
  color: var(--ink);
  font: inherit;
  margin-bottom: 1rem;
}
#search:focus {
  outline: 2px solid var(--accent);
  outline-offset: 1px;
}
.nav-list {
  list-style: none;
  margin: 0;
  padding: 0;
  display: flex;
  flex-direction: column;
  gap: 0.2rem;
}
.nav-list a {
  display: block;
  padding: 0.35rem 0.5rem;
  border-radius: 6px;
  color: var(--ink);
  text-decoration: none;
  font-size: 0.92rem;
}
.nav-list a:hover,
.nav-list a[aria-current="page"] {
  background: var(--bg-elev);
  color: var(--accent);
}
.main {
  padding: 1.5rem clamp(1rem, 3vw, 2.5rem) 3rem;
}
.article {
  max-width: var(--max);
  background: var(--bg-elev);
  border: 1px solid var(--line);
  border-radius: var(--radius);
  box-shadow: var(--shadow);
  padding: clamp(1.25rem, 2.5vw, 2.25rem);
}
.article h1, .article h2, .article h3, .article h4 {
  font-family: var(--font-display);
  letter-spacing: -0.015em;
  line-height: 1.25;
}
.article h1 { font-size: clamp(1.6rem, 2.4vw, 2.1rem); margin-top: 0; }
.article h2 { margin-top: 1.8rem; border-bottom: 1px solid var(--line); padding-bottom: 0.35rem; }
.article pre {
  background: var(--code-bg);
  border: 1px solid var(--line);
  border-radius: 8px;
  padding: 0.9rem 1rem;
  overflow: auto;
  font-family: var(--font-mono);
  font-size: 0.88rem;
}
.article code {
  font-family: var(--font-mono);
  font-size: 0.9em;
  background: var(--code-bg);
  padding: 0.1em 0.35em;
  border-radius: 4px;
}
.article pre code { background: transparent; padding: 0; }
.table-wrap { overflow-x: auto; margin: 1rem 0; }
table {
  border-collapse: collapse;
  width: 100%;
  font-size: 0.95rem;
}
th, td {
  border: 1px solid var(--line);
  padding: 0.5rem 0.65rem;
  vertical-align: top;
}
th { background: var(--sidebar); text-align: left; }
blockquote {
  margin: 1rem 0;
  padding: 0.2rem 0 0.2rem 1rem;
  border-left: 3px solid var(--accent);
  color: var(--muted);
}
.home-hero h1 {
  font-family: var(--font-display);
  font-size: clamp(2rem, 4vw, 2.8rem);
  margin: 0 0 0.5rem;
}
.home-hero p { color: var(--muted); max-width: 42rem; }
.card-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
  gap: 0.75rem;
  margin-top: 1.5rem;
}
.card-grid a {
  display: block;
  padding: 0.9rem 1rem;
  border: 1px solid var(--line);
  border-radius: 8px;
  background: var(--bg);
  color: var(--ink);
  text-decoration: none;
}
.card-grid a:hover { border-color: var(--accent); }
#search-results { margin-top: 1rem; }
#search-results:empty { display: none; }
.search-hit {
  border-bottom: 1px solid var(--line);
  padding: 0.75rem 0;
}
.search-hit a { font-weight: 600; text-decoration: none; }
.search-hit p { margin: 0.25rem 0 0; color: var(--muted); font-size: 0.92rem; }
.footer-meta {
  margin-top: 2rem;
  color: var(--muted);
  font-size: 0.85rem;
}
@media (max-width: 900px) {
  .layout { grid-template-columns: 1fr; }
  .sidebar {
    position: relative;
    height: auto;
    border-right: none;
    border-bottom: 1px solid var(--line);
  }
}
"""

# Fix accidental typo in CSS accent-2 light value
SITE_CSS = SITE_CSS.replace("--accent-2: # Pan5b1a;", "--accent-2: #c28c1a;")

SITE_JS = r"""
(function () {
  const input = document.getElementById("search");
  const results = document.getElementById("search-results");
  if (!input || !results) return;
  let index = [];
  fetch("search-index.json")
    .then((r) => r.json())
    .then((data) => { index = data; })
    .catch(() => { index = []; });

  function escapeHtml(s) {
    return s.replace(/[&<>"']/g, (c) => ({
      "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;"
    }[c]));
  }

  function search(q) {
    q = q.trim().toLowerCase();
    results.innerHTML = "";
    if (q.length < 2) return;
    const hits = [];
    for (const item of index) {
      const hay = (item.title + " " + item.text).toLowerCase();
      if (hay.includes(q)) {
        const pos = hay.indexOf(q);
        const start = Math.max(0, pos - 40);
        const snippet = item.text.slice(start, start + 120);
        hits.push({ item, snippet });
      }
      if (hits.length >= 25) break;
    }
    if (!hits.length) {
      results.innerHTML = "<p class='search-hit'>No matches.</p>";
      return;
    }
    results.innerHTML = hits.map(({ item, snippet }) =>
      `<div class="search-hit"><a href="${escapeHtml(item.href)}">${escapeHtml(item.title)}</a>` +
      `<p>${escapeHtml(snippet)}…</p></div>`
    ).join("");
  }

  let timer = null;
  input.addEventListener("input", () => {
    clearTimeout(timer);
    timer = setTimeout(() => search(input.value), 80);
  });
})();
"""


def page_shell(
    *,
    title: str,
    nav_html: str,
    body_html: str,
    active_slug: str | None,
) -> str:
    safe_title = html.escape(title, quote=False)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{safe_title} · PAREK Framework</title>
<meta name="description" content="PAREK Framework — Post-Quantum Cryptography Transition Handbook">
<style>
{SITE_CSS}
</style>
</head>
<body>
<div class="layout">
<aside class="sidebar" aria-label="Chapter navigation">
  <a class="brand" href="index.html">PAREK</a>
  <div class="brand-sub">PQC Transition Handbook v0.4</div>
  <label class="visually-hidden" for="search" style="position:absolute;left:-9999px">Search</label>
  <input id="search" type="search" placeholder="Search handbook…" autocomplete="off">
  <div id="search-results" aria-live="polite"></div>
  <nav>
    <ul class="nav-list">
{nav_html}
    </ul>
  </nav>
</aside>
<main class="main">
{body_html}
<p class="footer-meta">Generated by <code>scripts/build_html.py</code> · MIT · <a href="https://www.pqc.lt/">pqc.lt</a></p>
</main>
</div>
<script>
{SITE_JS}
</script>
</body>
</html>
"""


def build_nav(chapters: list[Chapter], active: str | None) -> str:
    items: list[str] = [
        f'      <li><a href="index.html"{' aria-current="page"' if active is None else ""}>Home</a></li>'
    ]
    for ch in chapters:
        cur = ' aria-current="page"' if ch.slug == active else ""
        label = html.escape(ch.title, quote=False)
        href = html.escape(f"{ch.slug}.html", quote=True)
        items.append(f'      <li><a href="{href}"{cur}>{label}</a></li>')
    return "\n".join(items)


def load_chapters() -> list[Chapter]:
    chapters: list[Chapter] = []
    for slug, path in CHAPTERS:
        if not path.is_file():
            raise FileNotFoundError(f"missing chapter source: {path}")
        raw = path.read_text(encoding="utf-8")
        body = strip_yaml_front_matter(raw)
        title = extract_title(body, slug)
        html_body, plain = markdown_to_html(body)
        chapters.append(
            Chapter(
                slug=slug,
                source=path,
                title=title,
                body_md=body,
                html_body=html_body,
                plain_text=plain,
            )
        )
    return chapters


def write_site(out_dir: Path, chapters: list[Chapter]) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)

    search_index = [
        {
            "slug": ch.slug,
            "href": f"{ch.slug}.html",
            "title": ch.title,
            "text": ch.plain_text[:20000],
        }
        for ch in chapters
    ]
    (out_dir / "search-index.json").write_text(
        json.dumps(search_index, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    # Home
    cards = "\n".join(
        f'<a href="{html.escape(ch.slug + ".html", quote=True)}">'
        f"<strong>{html.escape(ch.title, quote=False)}</strong></a>"
        for ch in chapters
    )
    home_body = f"""
<article class="article home-hero">
  <h1>PAREK Framework</h1>
  <p>Post-Quantum Cryptography Transition Handbook (v0.4). Search the chapters, or open the Lithuanian summary and positioning note from the sidebar.</p>
  <div class="card-grid">
{cards}
  </div>
</article>
"""
    (out_dir / "index.html").write_text(
        page_shell(
            title="Home",
            nav_html=build_nav(chapters, None),
            body_html=home_body,
            active_slug=None,
        ),
        encoding="utf-8",
    )

    for ch in chapters:
        body = f'<article class="article" id="content">\n{ch.html_body}\n</article>'
        (out_dir / f"{ch.slug}.html").write_text(
            page_shell(
                title=ch.title,
                nav_html=build_nav(chapters, ch.slug),
                body_html=body,
                active_slug=ch.slug,
            ),
            encoding="utf-8",
        )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Build static HTML handbook")
    parser.add_argument(
        "--out",
        type=Path,
        default=ROOT / "_site",
        help="Output directory (default: _site)",
    )
    args = parser.parse_args(argv)
    out_dir = args.out.resolve()
    try:
        chapters = load_chapters()
        write_site(out_dir, chapters)
    except Exception as exc:  # noqa: BLE001 — surface build errors clearly
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    print(f"build_html: wrote {len(chapters)} chapters to {out_dir}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
