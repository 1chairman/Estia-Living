# -*- coding: utf-8 -*-
"""
ΕΣΤΙΑ — στρώμα περιεχομένου (content layer).

Τρεις δουλειές, πάνω στο ίδιο HTML:

  annotate(html, page)        βάζει data-t / data-tt / data-i σε κάθε
                              επεξεργάσιμο στοιχείο. Δεν αλλάζει τίποτα άλλο.
  extract(html)               διαβάζει τα σημαδεμένα στοιχεία -> dict
  refill(html, values)        ξαναγράφει τα σημαδεμένα στοιχεία από το dict

Γιατί υπάρχει: το site παράγεται από το _gen.py. Χωρίς αυτό το αρχείο, κάθε
ανασχεδιασμός θα έσβηνε ό,τι έχει γραφτεί από τη Διαχείριση. Με αυτό, το
_gen.py παράγει το νέο σχέδιο και μετά ξαναγεμίζει το περιεχόμενο από το
content.json.

Καμία εξάρτηση — μόνο η standard library.
"""

import re, json, os

# ─────────────────────────────────────────────────────────── tokenizer

TAG_RE = re.compile(
    r'<(/?)([a-zA-Z][a-zA-Z0-9:-]*)((?:"[^"]*"|\'[^\']*\'|[^>"\'])*?)(/?)>', re.S)
COMMENT_RE = re.compile(r'<!--.*?-->', re.S)
RAWTEXT = {'script', 'style', 'textarea', 'pre'}
VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link',
        'meta', 'param', 'source', 'track', 'wbr',
        # svg leaves that the generator writes self-closed
        'path', 'circle', 'rect', 'line', 'polyline', 'polygon', 'ellipse', 'use', 'stop'}


class Node:
    __slots__ = ('tag', 'attrs', 'o0', 'o1', 'c0', 'c1', 'kids', 'parent')

    def __init__(self, tag, attrs, o0, o1, parent):
        self.tag, self.attrs = tag, attrs
        self.o0, self.o1 = o0, o1      # offsets of the opening tag
        self.c0 = self.c1 = o1         # offsets of the closing tag
        self.kids, self.parent = [], parent

    def inner(self, html):
        return html[self.o1:self.c0]

    def cls(self):
        m = re.search(r'\bclass\s*=\s*"([^"]*)"', self.attrs)
        return m.group(1).split() if m else []

    def attr(self, name):
        m = re.search(r'\b' + re.escape(name) + r'\s*=\s*"([^"]*)"', self.attrs)
        return m.group(1) if m else None


def parse(html):
    """Builds a tree of Nodes. Returns the list of top-level nodes."""
    skip = [(m.start(), m.end()) for m in COMMENT_RE.finditer(html)]

    def in_skip(i):
        return any(a <= i < b for a, b in skip)

    root = Node('#root', '', 0, 0, None)
    stack, raw_until = [root], None
    for m in TAG_RE.finditer(html):
        if in_skip(m.start()):
            continue
        closing, tag, attrs, selfclose = m.group(1), m.group(2).lower(), m.group(3), m.group(4)
        if raw_until:
            if closing and tag == raw_until:
                raw_until = None
                n = stack.pop()
                n.c0, n.c1 = m.start(), m.end()
            continue
        if closing:
            # unwind to the matching open tag (tolerant of stray closers)
            for i in range(len(stack) - 1, 0, -1):
                if stack[i].tag == tag:
                    del stack[i + 1:]
                    n = stack.pop()
                    n.c0, n.c1 = m.start(), m.end()
                    break
            continue
        n = Node(tag, attrs, m.start(), m.end(), stack[-1])
        stack[-1].kids.append(n)
        if selfclose or tag in VOID:
            n.c0 = n.c1 = m.end()
        else:
            stack.append(n)
            if tag in RAWTEXT:
                raw_until = tag
    return root


def walk(node):
    for k in node.kids:
        yield k
        yield from walk(k)


# ─────────────────────────────────────────────────── what is editable

# tags whose text a person may rewrite
SIMPLE = {'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'label', 'option', 'button',
          'figcaption', 'summary', 'th', 'td', 'legend'}
RICH = {'p', 'blockquote'}
LISTS = {'ul', 'ol'}
# inline tags allowed to sit inside an editable element
INLINE = {'a', 'em', 'strong', 'b', 'i', 'span', 'br', 'small', 'sup', 'sub',
          'u', 'code', 'svg', 'path', 'circle', 'rect', 'line', 'polyline',
          'polygon', 'ellipse', 'g', 'img', 'wbr', 'abbr', 'time', 'mark'}

SKIP_CLASS = {'nav-chev'}


TAG_STRIP = re.compile(r'<[^>]+>')


def _has_text(n, html):
    """True when the element shows actual words — not just an icon."""
    t = TAG_STRIP.sub('', n.inner(html))
    return bool(t.replace('&nbsp;', ' ').strip())


def _leafish(n):
    """True when every descendant element is inline — i.e. the element holds
    text, not layout."""
    return all(k.tag in INLINE for k in walk(n))


# a few generator-specific spans carry real copy
SPAN_CLASSES = {'stat-num', 'stat-label', 'brand-txt'}
DIV_CLASSES = {'stat-num', 'stat-label', 'cite', 'note', 'eyebrow'}


def kind_of(n, html):
    if not _has_text(n, html):
        return None
    if n.tag in LISTS:
        items = [k for k in n.kids if k.tag == 'li']
        others = [k for k in n.kids if k.tag != 'li']
        if items and not others and all(_leafish(k) for k in items):
            return 'l'
        return None
    if n.tag == 'li':
        return None
    if n.tag in SIMPLE and _leafish(n):
        return 't'
    if n.tag in RICH and _leafish(n):
        return 'h'
    if n.tag == 'a' and _leafish(n):
        if any(c.startswith('btn') for c in n.cls()) or _in_chrome(n):
            return 't'
        return None
    if n.tag == 'div' and _leafish(n) and (set(n.cls()) & DIV_CLASSES):
        return 't'
    return None


def _in_chrome(n):
    p = n.parent
    while p is not None:
        if p.tag in ('header', 'footer'):
            return True
        p = p.parent
    return False


# ─────────────────────────────────────────────────────────── key names

def _scope(n, page):
    """ui.nav / ui.foot for the shared chrome, <page>.s<N> inside main."""
    p, chain = n, []
    while p is not None and p.tag != '#root':
        chain.append(p)
        p = p.parent
    chain.reverse()
    for i, a in enumerate(chain):
        if a.tag == 'header':
            return 'ui.nav'
        if a.tag == 'footer':
            return 'ui.foot'
    # top-level <section> index
    sec = None
    for a in chain:
        if a.tag == 'section':
            sec = a
            break
    if sec is None:
        return page + '.x'
    body = sec.parent
    idx = [k for k in body.kids if k.tag == 'section'].index(sec) + 1
    return '%s.s%d' % (page, idx)


def annotate(html, page):
    """Adds data-t / data-tt to editable elements and data-i to images.
    Returns new HTML. Idempotent: already-marked elements keep their key."""
    root = parse(html)
    counters, edits = {}, []

    for n in walk(root):
        if 'data-t' in n.attrs or 'data-i' in n.attrs:
            continue
        if set(n.cls()) & SKIP_CLASS:
            continue

        if n.tag == 'img':
            scope = _scope(n, page)
            c = counters.setdefault((scope, 'img'), 0) + 1
            counters[(scope, 'img')] = c
            key = '%s.img.%d' % (scope, c)
            edits.append((n.o1 - (2 if n.attrs.rstrip().endswith('/') else 1),
                          ' data-i="%s"' % key))
            continue

        k = kind_of(n, html)
        if not k:
            continue
        if k in ('t', 'h'):
            core = split_shell(n.inner(html))[1]
            if sanitize(core, k) != core:
                continue   # design-specific markup here — leave it to the generator
        else:
            keep = True
            for li in [x for x in n.kids if x.tag == 'li']:
                t = LI_PREFIX_RE.sub('', li.inner(html)).strip()
                if sanitize(t, 'l') != t:
                    keep = False
            if not keep:
                continue
        scope = _scope(n, page)
        c = counters.setdefault((scope, n.tag), 0) + 1
        counters[(scope, n.tag)] = c
        key = '%s.%s.%d' % (scope, n.tag, c)
        edits.append((n.o1 - 1, ' data-t="%s" data-tt="%s"' % (key, k)))

    for pos, text in sorted(edits, reverse=True):
        html = html[:pos] + text + html[pos:]
    return html


# ────────────────────────────────────────────────── the untouchable shell
# Some editable elements carry an icon or a specially styled fragment that a
# person must not have to retype: the chevron in a menu item, the ✓ in a
# list, the small "τ.μ." after a number. Those are split off, kept byte for
# byte, and put back on save.
_SHELL = r'(?:<svg\b[\s\S]*?</svg>|<img\b[^>]*?/?>|<span\s[^>]*style="[^"]*"[^>]*>[\s\S]*?</span>)'
PRE_RE = re.compile(r'^\s*(?:' + _SHELL + r'\s*)+')
POST_RE = re.compile(r'(?:\s*' + _SHELL + r')+\s*$')


LI_PREFIX_RE = re.compile(r'^\s*(<svg\b.*?</svg>\s*)', re.S)


def split_shell(inner):
    """inner -> (pre, core, post)"""
    m = PRE_RE.match(inner)
    pre, rest = (m.group(0), inner[m.end():]) if m else ('', inner)
    m = POST_RE.search(rest)
    post, core = (m.group(0), rest[:m.start()]) if m else ('', rest)
    return pre, core, post


# ────────────────────────────────────────────────────── extract / refill

def extract(html):
    """Marked HTML -> {key: value}. Lists become {'items': [...], 'pre': '...'}"""
    root, out = parse(html), {}
    for n in walk(root):
        key = n.attr('data-t')
        if key:
            kind = n.attr('data-tt') or 't'
            inner = n.inner(html)
            if kind == 'l':
                items, pre = [], ''
                for li in [k for k in n.kids if k.tag == 'li']:
                    t = li.inner(html)
                    m = LI_PREFIX_RE.match(t)
                    if m:
                        pre = pre or m.group(1)
                        t = t[m.end():]
                    items.append(t.strip())
                out[key] = {'items': items, 'pre': pre}
            else:
                out[key] = split_shell(inner)[1].strip()
        ikey = n.attr('data-i')
        if ikey:
            out[ikey] = {'src': n.attr('src') or '', 'alt': n.attr('alt') or ''}
    return out


def lists(html):
    """Το αρχικό περιεχόμενο κάθε data-list — ώστε, αν διαγραφούν όλα τα
    άρθρα, η σελίδα να επιστρέψει εκεί που ήταν αντί να μείνει με κάρτες
    που δεν υπάρχουν πια."""
    root, out = parse(html), {}
    for n in walk(root):
        k = n.attr('data-list')
        if k:
            out[k] = n.inner(html)
    return out


def kinds(html):
    """key -> 't' | 'h' | 'l' | 'img'. Tells the Διαχείριση which editor to show."""
    root, out = parse(html), {}
    for n in walk(root):
        k = n.attr('data-t')
        if k:
            out[k] = n.attr('data-tt') or 't'
        k = n.attr('data-i')
        if k:
            out[k] = 'img'
    return out


# what HTML a person may leave inside a value
ALLOWED = {'t': {'em', 'strong', 'b', 'i', 'br', 'span', 'small', 'sup', 'sub'},
           'h': {'em', 'strong', 'b', 'i', 'br', 'span', 'small', 'sup', 'sub', 'a'},
           'l': {'em', 'strong', 'b', 'i', 'br', 'span', 'small', 'sup', 'sub', 'a'}}
HREF_OK = re.compile(r'^(https?:|mailto:|tel:|#|/|[\w.-]+\.html|[\w./-]+)', re.I)


def sanitize(value, kind='t'):
    """Allowlist. Anything not explicitly permitted is escaped, so a stray
    <script> shows up as text instead of running."""
    allowed, out, i = ALLOWED.get(kind, ALLOWED['t']), [], 0
    for m in TAG_RE.finditer(value):
        out.append(_esc_text(value[i:m.start()]))
        tag, attrs, closing = m.group(2).lower(), m.group(3), m.group(1)
        if tag in allowed:
            if tag == 'a' and not closing:
                href = re.search(r'\bhref\s*=\s*"([^"]*)"', attrs)
                h = href.group(1) if href else '#'
                if not HREF_OK.match(h) or h.lower().replace(' ', '').startswith(('javascript:', 'data:', 'vbscript:')):
                    h = '#'
                out.append('<a href="%s">' % _esc_attr(h))
            else:
                out.append('<%s%s>' % (closing + tag, '/' if m.group(4) else ''))
        else:
            out.append(_esc_text(m.group(0)))
        i = m.end()
    out.append(_esc_text(value[i:]))
    return ''.join(out)


def _esc_text(s):
    """Escapes only < and >. That is what stops a tag from being created, and
    it is idempotent — a text saved twice stays the same. Ampersands are left
    alone: "Υγεία & Ευεξία" must survive a round-trip unchanged, and a bare &
    cannot produce an element or an attribute.
    < and > are what matter for safety; & only affects entity spelling."""
    return s.replace('<', '&lt;').replace('>', '&gt;')


def _esc_attr(s):
    return _esc_text(s).replace('"', '&quot;').replace("'", '&#39;')


def _list_spacing(n, html):
    """Keeps the generator's own indentation between <li> items, so an
    untouched list produces a byte-identical file."""
    inner = n.inner(html)
    items = [k for k in n.kids if k.tag == 'li']
    if not items:
        return '', ''
    sep = inner[:items[0].o0 - n.o1]
    tail = inner[items[-1].c1 - n.o1:]
    return sep, tail


def refill(html, values):
    """Writes values back into the marked elements. Unknown keys are ignored,
    missing keys keep whatever the design shipped with."""
    root, edits = parse(html), []
    for n in walk(root):
        key = n.attr('data-t')
        if key and key in values:
            kind = n.attr('data-tt') or 't'
            v = values[key]
            if kind == 'l':
                if not isinstance(v, dict):
                    continue
                pre = v.get('pre', '')
                sep, tail = _list_spacing(n, html)
                body = ''.join(sep + '<li>%s%s</li>' % (pre, sanitize(it, 'l'))
                               for it in v.get('items', [])) + tail
                edits.append((n.o1, n.c0, body))
            elif isinstance(v, str):
                pre, _core, post = split_shell(n.inner(html))
                edits.append((n.o1, n.c0, pre + sanitize(v, kind) + post))
        ikey = n.attr('data-i')
        if ikey and ikey in values and isinstance(values[ikey], dict):
            v = values[ikey]
            a = n.attrs
            if v.get('src'):
                a = re.sub(r'\bsrc\s*=\s*"[^"]*"', lambda _m: 'src="%s"' % _esc_attr(v['src']), a, count=1)
            if 'alt' in v:
                if re.search(r'\balt\s*=\s*"', a):
                    a = re.sub(r'\balt\s*=\s*"[^"]*"', lambda _m: 'alt="%s"' % _esc_attr(v['alt']), a, count=1)
                else:
                    a = a + ' alt="%s"' % _esc_attr(v['alt'])
            edits.append((n.o0, n.o1, '<%s%s>' % (n.tag, a)))

    for a, b, text in sorted(edits, reverse=True):
        html = html[:a] + text + html[b:]
    return html


# ─────────────────────────────────────────────────────────────── file io

ROOT = os.path.dirname(os.path.abspath(__file__))
# content.json  — written by the Διαχείριση. Holds ONLY what a person changed
#                 (plus news, blog, settings). An empty file means "the design
#                 as shipped", and deleting a key is how "επαναφορά" works.
# design.json   — written by _gen.py. The original copy of every marked
#                 element, so the Διαχείριση can offer "επαναφορά στο αρχικό"
#                 and show ΕΛ/EN side by side without running Python.
STORE = os.path.join(ROOT, 'content.json')
DESIGN = os.path.join(ROOT, 'design.json')

EMPTY = {'version': 1, 'text': {'el': {}, 'en': {}}, 'images': {},
         'news': [], 'blog': [], 'settings': {}, 'notice': None, 'trash': []}


def _read(path, fallback):
    if os.path.exists(path):
        try:
            with open(path, encoding='utf-8') as f:
                return json.load(f)
        except (ValueError, OSError):
            pass
    return fallback


def _write(path, data):
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=1, sort_keys=True)
    os.replace(path, path)


def load():
    d = _read(STORE, None)
    if not d:
        return json.loads(json.dumps(EMPTY))
    for k, v in EMPTY.items():
        d.setdefault(k, v)
    d['text'].setdefault('el', {})
    d['text'].setdefault('en', {})
    return d


def save(data):
    _write(STORE, data)


def load_design():
    return _read(DESIGN, {'version': 1, 'pages': [], 'text': {'el': {}, 'en': {}},
                          'images': {'el': {}, 'en': {}}})


def save_design(data):
    _write(DESIGN, data)


def values_for(content, lang, prefix=''):
    """Merges text and image overrides into one dict for refill().

    Image sources are stored once, relative to the repo root, and get the
    right prefix per page depth here — so an upload shows up on the Greek
    page and on its English twin without being stored twice."""
    out = dict(content.get('text', {}).get(lang, {}))
    for key, v in (content.get('images') or {}).items():
        if not isinstance(v, dict):
            continue
        img = {}
        if v.get('src'):
            img['src'] = prefix + v['src']
        alt = v.get('alt_' + lang)
        if alt is not None:
            img['alt'] = alt
        if img:
            out[key] = img
    return out
