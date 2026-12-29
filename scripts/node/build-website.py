#!/usr/bin/env python3
"""Generate the Lamdera public view and static assets from portable website HTML.
The HTML/CSS remain the editable source; there is no CMS, tracking or client intake.
"""
from html.parser import HTMLParser
from pathlib import Path
import json
import shutil

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / 'website'
VOID = {'area','base','br','col','embed','hr','img','input','link','meta','param','source','track','wbr'}

def elm_string(value):
    return json.dumps(value, ensure_ascii=False)

class Parser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tree = []
        self.stack = [self.tree]
        self.body = False
    def handle_starttag(self, tag, attrs):
        if tag == 'body':
            self.body = True
            return
        if not self.body:
            return
        # HTMLParser normalises names; SVG viewBox is case-sensitive.
        attrs = [('viewBox' if k == 'viewbox' else k, v or '') for k,v in attrs]
        # Native same-page anchors scroll without SPA routing interception.
        if tag == 'a' and any(k == 'href' and v.startswith('#') for k,v in attrs):
            attrs.append(('target', '_self'))
        node = [tag, attrs, []]
        self.stack[-1].append(node)
        if tag not in VOID:
            self.stack.append(node[2])
    def handle_endtag(self, tag):
        if tag == 'body':
            self.body = False
        elif self.body and tag not in VOID:
            self.stack.pop()
    def handle_data(self, value):
        if self.body and value.strip():
            self.stack[-1].append(value)

def render(node):
    if isinstance(node, str):
        return 'Html.text ' + elm_string(node)
    tag, attrs, children = node
    attributes = ', '.join('Attr.attribute ' + elm_string(k) + ' ' + elm_string(v) for k,v in attrs)
    constructor = 'Svg.node' if tag in {'svg', 'path'} else 'Html.node'
    return '(' + constructor + ' ' + elm_string(tag) + ' [ ' + attributes + ' ] [ ' + ', '.join(render(n) for n in children) + ' ])'

html = (SOURCE / 'index.html').read_text()
p = Parser()
p.feed(html)
module = '''module Website exposing (view)

{-| Generated from website/index.html by scripts/node/build-website.py. -}
import Browser
import Html
import Html.Attributes as Attr
import Svg

view : model -> Browser.Document msg
view _ =
    { title = "Synthesis Frame | Pre-VDR Readiness"
    , body = [ ''' + ', '.join(render(n) for n in p.tree) + ''' ]
    }
'''
(ROOT / 'src' / 'Website.elm').write_text(module)
head = html.split('<head>',1)[1].split('</head>',1)[0]
(ROOT / 'head.html').write_text(head.strip() + '\n')
for filename in ['styles.css', 'favicon.svg']:
    shutil.copyfile(SOURCE / filename, ROOT / 'public' / filename)
shutil.copytree(SOURCE / 'assets', ROOT / 'public' / 'assets', dirs_exist_ok=True)
# Portable static version is also available for no-build recovery and visual checks.
shutil.copyfile(SOURCE / 'index.html', ROOT / 'public' / 'site.html')
print('Generated Website.elm, head.html and self-contained public assets.')
