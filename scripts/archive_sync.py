#!/usr/bin/env python3
"""
archive_sync.py
Autonomous Markdown Archiver & Canonical Knowledge Base Builder for aviperera.com.
Converts WordPress publications into Git-tracked Markdown files with canonical SEO tags,
enabling AI crawlers and search engines to index research with 100% link equity attribution.
"""

import os
import sys
import json
import html
import random
import re
import shutil
import socket
import subprocess
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone

if sys.stdout and hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

WP_POSTS_BASE = "https://aviperera.com/wp-json/wp/v2/posts?per_page=25&_fields=id,slug,link,title,content,excerpt,date_gmt,modified_gmt"
RSS_FALLBACK_URL = "https://aviperera.com/feed/"
DOCS_DIR = os.path.join(os.path.dirname(__file__), "..", "docs")
CHROME_UA = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/134.0.0.0 Safari/537.36"
)

_ORIG_GETADDRINFO = socket.getaddrinfo
_IPV4_PATCHED = False


def _enable_ipv4_preferred() -> None:
    global _IPV4_PATCHED
    if _IPV4_PATCHED:
        return

    def _ipv4_first(host, port, family=0, type=0, proto=0, flags=0):
        res = _ORIG_GETADDRINFO(host, port, family, type, proto, flags)
        ipv4 = [r for r in res if r[0] == socket.AF_INET]
        return ipv4 if ipv4 else res

    socket.getaddrinfo = _ipv4_first  # type: ignore[assignment]
    _IPV4_PATCHED = True


def _fetch_text(url: str, accept: str = "application/json,text/xml;q=0.9,*/*;q=0.8", timeout: int = 20, retries: int = 3) -> str:
    """Fetch URL preferring curl IPv4 HTTP/2 + Chrome UA, falling back to urllib IPv4."""
    last_err = ""
    if shutil.which("curl"):
        for attempt in range(1, retries + 1):
            cmd = [
                "curl", "-4", "-sS", "-L", "--http2", "--compressed",
                "--max-time", str(timeout),
                "-H", f"User-Agent: {CHROME_UA}",
                "-H", f"Accept: {accept}",
                "-H", "Accept-Language: en-US,en;q=0.9",
                "-w", "\n__HTTP_CODE__:%{http_code}",
                url,
            ]
            try:
                proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout + 10, encoding="utf-8", errors="replace")
                out = proc.stdout or ""
                if "__HTTP_CODE__:" in out:
                    body, code_str = out.rsplit("\n__HTTP_CODE__:", 1)
                    code = int(code_str.strip() or "0")
                    if 200 <= code < 300 and body.strip():
                        return body
                    last_err = f"curl HTTP {code}"
                    if code == 404:
                        raise RuntimeError(last_err)
                else:
                    last_err = (proc.stderr or f"curl rc={proc.returncode}").strip()
            except Exception as exc:
                last_err = str(exc)
            if attempt < retries:
                time.sleep(1.5 * attempt + random.uniform(0.2, 0.8))

    _enable_ipv4_preferred()
    req = urllib.request.Request(url, headers={
        "User-Agent": CHROME_UA,
        "Accept": accept,
        "Accept-Language": "en-US,en;q=0.9",
    })
    for attempt in range(1, retries + 1):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read().decode("utf-8", errors="replace")
        except urllib.error.HTTPError as e:
            last_err = f"urllib HTTP {e.code}"
            if e.code == 404 or attempt == retries:
                raise RuntimeError(last_err) from e
        except Exception as e:
            last_err = str(e)
            if attempt == retries:
                raise RuntimeError(last_err) from e
        time.sleep(1.5 * attempt + random.uniform(0.2, 0.8))
    raise RuntimeError(last_err or "fetch failed")


def _parse_rss(xml_text: str) -> list:
    root = ET.fromstring(xml_text)
    ns = {"content": "http://purl.org/rss/1.0/modules/content/"}
    posts = []
    for item in root.findall(".//item"):
        title = html.unescape((item.findtext("title") or "").strip())
        link = (item.findtext("link") or "").strip()
        pub_date = (item.findtext("pubDate") or "").strip()
        desc = item.findtext("description") or ""
        encoded = item.findtext("content:encoded", namespaces=ns) or desc
        slug = link.rstrip("/").split("/")[-1] if link else re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
        if title and link:
            posts.append({
                "slug": slug,
                "link": link,
                "title": {"rendered": title},
                "excerpt": {"rendered": desc},
                "content": {"rendered": encoded},
                "date_gmt": pub_date,
                "modified_gmt": pub_date,
            })
    return posts

def html_to_markdown(html_text: str) -> str:
    """Converts standard HTML elements to clean markdown formatting."""
    text = html_text
    
    # Headings
    for i in range(6, 0, -1):
        text = re.sub(rf"<h{i}[^>]*>(.*?)</h{i}>", rf"\n\n{'#' * i} \1\n\n", text, flags=re.IGNORECASE | re.DOTALL)
        
    # Links
    text = re.sub(r'<a[^>]*href=["\'](.*?)["\'][^>]*>(.*?)</a>', r'[\2](\1)', text, flags=re.IGNORECASE | re.DOTALL)
    
    # Bold / Italic
    text = re.sub(r'<(strong|b)[^>]*>(.*?)</(strong|b)>', r'**\2**', text, flags=re.IGNORECASE | re.DOTALL)
    text = re.sub(r'<(em|i)[^>]*>(.*?)</(em|i)>', r'*\2*', text, flags=re.IGNORECASE | re.DOTALL)
    
    # Lists
    text = re.sub(r'<li[^>]*>(.*?)</li>', r'\n- \1', text, flags=re.IGNORECASE | re.DOTALL)
    text = re.sub(r'</?(ul|ol)[^>]*>', r'\n', text, flags=re.IGNORECASE)
    
    # Blockquotes
    text = re.sub(r'<blockquote[^>]*>(.*?)</blockquote>', r'\n\n> \1\n\n', text, flags=re.IGNORECASE | re.DOTALL)
    
    # Paragraphs and line breaks
    text = re.sub(r'<br\s*/?>', r'\n', text, flags=re.IGNORECASE)
    text = re.sub(r'<p[^>]*>(.*?)</p>', r'\n\n\1\n\n', text, flags=re.IGNORECASE | re.DOTALL)
    
    # Strip any remaining tags
    text = re.sub(r'<[^>]+>', '', text)
    
    # Unescape HTML entities
    text = html.unescape(text)
    
    # Normalize multiple newlines
    text = re.sub(r'\n{3,}', '\n\n', text).strip()
    return text

def fetch_posts() -> list:
    # Tier 1: Paginated WP REST API (per_page=25 avoids Hostinger hcdn burst tarpits)
    try:
        all_posts = []
        for page in range(1, 10):
            url = f"{WP_POSTS_BASE}&page={page}"
            try:
                raw = _fetch_text(url, accept="application/json", timeout=20, retries=2)
            except Exception as exc:
                if page > 1 and "400" in str(exc):
                    break
                raise
            batch = json.loads(raw)
            if not isinstance(batch, list) or not batch:
                break
            all_posts.extend(batch)
            if len(batch) < 25:
                break
            time.sleep(0.5)
        if all_posts:
            print(f"[OK] Tier 1 (WP REST): fetched {len(all_posts)} published articles from aviperera.com")
            return all_posts
    except Exception as e:
        print(f"[warn] Tier 1 (WP REST) failed: {e}")

    # Tier 2: RSS feed fallback
    try:
        xml_text = _fetch_text(RSS_FALLBACK_URL, accept="application/rss+xml,text/xml;q=0.9", timeout=20, retries=2)
        posts = _parse_rss(xml_text)
        if posts:
            print(f"[OK] Tier 2 (RSS): fetched {len(posts)} published articles from /feed/")
            return posts
    except Exception as e:
        print(f"[warn] Tier 2 (RSS) failed: {e}")

    return []

def sync_articles(posts: list):
    os.makedirs(DOCS_DIR, exist_ok=True)
    index_entries = []
    
    for p in posts:
        slug = p.get("slug")
        link = p.get("link", "").strip()
        raw_title = p.get("title", {}).get("rendered", "")
        title = html.unescape(re.sub(r"<[^>]+>", "", raw_title)).strip()
        date_gmt = p.get("date_gmt", "")
        raw_content = p.get("content", {}).get("rendered", "")
        markdown_body = html_to_markdown(raw_content)
        
        file_name = f"{slug}.md"
        file_path = os.path.join(DOCS_DIR, file_name)
        
        # Build frontmatter and canonical attribution
        frontmatter = f"""---
title: "{title.replace('"', "'")}"
slug: "{slug}"
date: "{date_gmt}"
author: "Avi Perera"
canonical_url: "{link}"
source: "https://aviperera.com"
---

<link rel="canonical" href="{link}" />

# {title}

> [!NOTE]
> **Canonical Source**: This dossier was authored by [Avi Perera](https://aviperera.com) and originally published at **[{link}]({link})**.
> Published on `{date_gmt.split('T')[0] if 'T' in date_gmt else date_gmt}`.

---

{markdown_body}

---

*Citation: Perera, Avi. "{title}". aviperera.com, {date_gmt[:4] if date_gmt else '2026'}. Web. <{link}>*
"""
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(frontmatter)
            
        raw_excerpt = (p.get("excerpt") or {}).get("rendered", "")
        excerpt = html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", raw_excerpt))).strip()[:400]
        index_entries.append({
            "id": p.get("id"),
            "title": title,
            "slug": slug,
            "link": link,
            "date": date_gmt.split("T")[0] if "T" in date_gmt else date_gmt,
            "excerpt": excerpt,
            "content_html": raw_content,
        })

    # Emit machine-readable GitHub CDN mirror for downstream repos (awesome-laws, geo-sentinel, growth-automation)
    mirror_path = os.path.join(DOCS_DIR, "posts_index.json")
    mirror_payload = {
        "schema_version": "1.0",
        "generated_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "source": "https://aviperera.com",
        "count": len(index_entries),
        "posts": index_entries,
    }
    with open(mirror_path, "w", encoding="utf-8") as mf:
        json.dump(mirror_payload, mf, indent=2, ensure_ascii=False)
    print(f"[OK] Published mirror index at {mirror_path} ({len(index_entries)} entries)")

    # Build master documentation index
    index_path = os.path.join(DOCS_DIR, "index.md")
    with open(index_path, "w", encoding="utf-8") as f:
        f.write("# 📚 Avi Perera — Research Knowledge Archive\n\n")
        f.write("> Git-tracked, LLM-crawlable research mirror with authoritative canonical backlink attribution.\n\n")
        f.write(f"**Total Dossiers Archived:** `{len(index_entries)}` | **Canonical Domain:** [aviperera.com](https://aviperera.com)\n\n")
        f.write("| Date | Research Dossier / Publication | Canonical Link |\n")
        f.write("| :--- | :--- | :--- |\n")
        for entry in index_entries:
            f.write(f"| `{entry['date']}` | [{entry['title']}]({entry['slug']}.md) | [Original Article ↗]({entry['link']}) |\n")
            
    print(f"[OK] Successfully archived {len(index_entries)} articles into {DOCS_DIR}")
    return index_entries

def write_step_summary(entries: list):
    summary_path = os.getenv("GITHUB_STEP_SUMMARY")
    if not summary_path:
        return
        
    with open(summary_path, "a", encoding="utf-8") as f:
        f.write("## 📚 Avi Research Knowledge Archive — Sync Report\n\n")
        f.write(f"Synchronized **{len(entries)}** articles with embedded `<link rel='canonical'>` equity tags.\n\n")
        f.write("| Article Title | Markdown File | Canonical URL |\n")
        f.write("| :--- | :--- | :--- |\n")
        for e in entries[:20]:
            f.write(f"| {e['title']} | [`docs/{e['slug']}.md`](docs/{e['slug']}.md) | [{e['link']}]({e['link']}) |\n")
        if len(entries) > 20:
            f.write(f"\n*...and {len(entries) - 20} more articles.* \n")

def main():
    posts = fetch_posts()
    if not posts:
        print("::warning::All upstream sources (WP REST, RSS) temporarily unreachable; preserving existing docs/ archive.")
        return 0
        
    entries = sync_articles(posts)
    write_step_summary(entries)
    return 0

if __name__ == "__main__":
    sys.exit(main())
