#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Bounded public-tree checks: local Markdown links/fragments, JSON/SVG, leaks.

Not a security audit, remote URL checker or physical validation. No dependencies.
"""
from pathlib import Path
from urllib.parse import unquote, urlsplit
import json
import re
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r'\]\(([^\s)]+)(?:\s+"[^"]*")?\)|(?:src|href)=["\']([^"\']+)["\']')
LEAK = re.compile(r'(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|-----BEGIN (?:OPENSSH |RSA |EC )?PRIVATE KEY-----|/opt/data/|/home/[A-Za-z0-9_-]+/|\b(?:10|192\.168)\.(?:\d{1,3}\.){1,2}\d{1,3}\b|\b(?:ssid|password|token)\s*[:=]\s*["\'][^"\'\s]{5,}["\'])', re.I)

def anchors(text):
    """GitHub-style slugs for this repo's ATX headings, including duplicates."""
    found = set(re.findall(r'(?:id|name)=["\']([^"\']+)["\']', text))
    counts = {}
    in_fence = False
    for line in text.splitlines():
        if line.startswith(('```', '~~~')):
            in_fence = not in_fence
        if in_fence:
            continue
        m = re.match(r'^#{1,6}\s+(.+?)\s*#*\s*$', line)
        if m:
            title = re.sub(r'<[^>]+>', '', m[1]).lower()
            title = re.sub(r'[^\w\- ]', '', title).replace(' ', '-')
            count = counts.get(title, 0)
            counts[title] = count + 1
            found.add(title if count == 0 else f'{title}-{count}')
    return found

def check_link(page, target, root):
    url = urlsplit(target)
    if url.scheme or url.netloc:
        return
    dest = (page.parent / unquote(url.path)).resolve() if url.path else page.resolve()
    if not dest.is_relative_to(root.resolve()):
        raise ValueError(f'{page}: link escapes repository: {target}')
    if not dest.exists():
        raise ValueError(f'{page}: missing path: {target}')
    if url.fragment:
        fragment = unquote(url.fragment)
        if dest.suffix.lower() == '.md':
            valid = anchors(dest.read_text())
        elif dest.suffix.lower() == '.svg':
            valid = {e.attrib['id'] for e in ET.parse(dest).iter() if 'id' in e.attrib}
        else:
            raise ValueError(f'{page}: unsupported local fragment target: {target}')
        if fragment not in valid:
            raise ValueError(f'{page}: missing fragment: {target}')

def check(root):
    files = [p for p in root.iterdir() if p.is_file()]
    for folder in ('docs', 'cad', 'assets', 'src', '.github'):
        files += [p for p in (root / folder).rglob('*') if p.is_file() and not any(x in p.parts for x in ('__pycache__', 'step', 'stl', 'coupons'))]
    links = 0
    for p in files:
        if p.suffix.lower() not in ('.md', '.json', '.svg', '.ini', '.cpp', '.yml', '.txt'):
            continue
        text = p.read_text()
        if LEAK.search(text):
            raise ValueError(f'{p.relative_to(root)}: possible private configuration/path/secret')
        if p.suffix == '.json':
            json.loads(text)
        if p.suffix == '.svg':
            ET.fromstring(text)
        if p.suffix == '.md':
            for match in LINK.finditer(text):
                check_link(p, match[1] or match[2], root)
                links += 1
    return links

if __name__ == '__main__':
    try:
        print(f'PASS public tree: {check(ROOT)} Markdown/HTML links (local paths and fragments), JSON/SVG syntax, bounded leak patterns')
    except (ValueError, ET.ParseError) as error:
        print(error, file=sys.stderr)
        sys.exit(1)
