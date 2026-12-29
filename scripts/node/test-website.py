#!/usr/bin/env python3
"""Check the preserved public source, local assets, contacts and boundaries."""
from html.parser import HTMLParser
from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parents[2]

class Source(HTMLParser):
    def __init__(self):
        super().__init__()
        self.images = []
        self.links = []
        self.ids = set()
        self.h1 = 0
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            self.ids.add(attrs['id'])
        if tag == 'img':
            assert 'alt' in attrs
            self.images.append(attrs['src'])
        if tag == 'a':
            self.links.append(attrs['href'])
        if tag == 'h1':
            self.h1 += 1

html = (ROOT / 'website/index.html').read_text()
p = Source()
p.feed(html)
assert p.h1 == 1
assert len(p.images) == 6
for src in p.images:
    assert src.startswith('/assets/')
    assert (ROOT / 'public' / src.lstrip('/')).stat().st_size > 1000
for href in p.links:
    if href.startswith('#'):
        assert href[1:] in p.ids
assert 'https://calendly.com/synthesisframe/30min' in p.links
assert 'mailto:synthesisframe@proton.me' in p.links
assert 'https://www.linkedin.com/in/morne-olivier-synthesis-frame/' in p.links
assert 'https://www.linkedin.com/company/synthesis-frame/?viewAsMember=true' in p.links
for phrase in ['no-fee', '2–3 working days', 'not a guaranteed delivery', 'Human-led', 'do not make funding decisions', 'SYNTHESISAI is the governed, AI-supported method']:
    assert phrase in html, phrase
for unwanted in ['<script', '<form', 'manus-storage', 'plausible', 'manus-analytics', 'cdn.tailwind']:
    assert unwanted not in html
for asset in json.loads((ROOT / 'records/recovered-assets.json').read_text()):
    assert hashlib.sha256((ROOT / asset['local_path']).read_bytes()).hexdigest() == asset['sha256']
assert 'https://synthesis-frame.sjalq.app/' in (ROOT / 'head.html').read_text()
assert 'This public website does not accept data.' in (ROOT / 'src/RPC.elm').read_text()
print('PASS: six local images, section anchors, contacts, source checksums, scope boundaries, and no forms/trackers.')
