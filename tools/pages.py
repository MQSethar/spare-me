"""Build the project's short guides from a deliberately small Markdown subset."""

from html import escape
from html.parser import HTMLParser
import json
import re
from urllib.parse import urlsplit

from check import ROOT, read, require

BASE = 'https://mqsethar.github.io/spare-me/'
PAGES = {'guide.html': 'HOW-TO-USE.md', 'research.html': 'docs/answers.md',
         'publish.html': 'docs/publish.md'}

SUMMARIES = {
    "guide.html": "Copy Spare Me into your chat settings on a phone or computer. Find your app, check your setup or remove the instructions.",
    "research.html": "Read the results of 30 questions on two small AI models. See the failures and download the 600 recorded replies.",
    "publish.html": "Find the right setup link for each app, share a comparison or check how to publish an updated Spare Me package.",
}


def inline(text):
    def sub(match):
        if match[1]:
            return '<code>' + escape(match[1]) + '</code>'
        label, url = match[2], match[3]
        require(url.startswith('https://'), 'Only HTTPS links allowed in the guides')
        href = url.removeprefix(BASE) or './'
        if href.startswith('#'):
            href = './' + href
        return f'<a href="{escape(href)}">{escape(label)}</a>'
    parts, cursor = [], 0
    for m in re.finditer(r"`([^`]+)`|\[([^\]]+)\]\(([^ )]+)\)", text):
        parts += [escape(text[cursor:m.start()]), sub(m)]
        cursor = m.end()
    return ''.join(parts) + escape(text[cursor:])


def slug(title):
    return re.sub('[^a-z0-9]+', '-', title.lower()).strip('-')


def render(source, landing, output):
    title, _, source = source.partition('\n')
    require(title.startswith('# '), 'Guide title missing')
    title = escape(title[2:])
    start = landing.split('<meta name="description"')[0]
    header = landing.split('<body>')[1].split('<main id="content">')[0]
    footer = landing.split('<footer>')[1].split('</footer>')[0]
    nav = ['<nav class="toc" aria-label="On this page" id="contents">']
    for n, label in re.findall(r"^(#{2,3}) (.+)$", source, re.M):
        nav.append(f'<a class="level{len(n)}" href="#{slug(label)}">{escape(label)}</a>')
    nav.append('</nav>')
    page_title = title if "Spare Me" in title else title + " · Spare Me"
    summary = escape(SUMMARIES[output])
    parts = [start, f'<title>{page_title}</title>',
             f'<meta name="description" content="{summary}">',
             f'<meta property="og:title" content="{page_title}">',
             f'<meta property="og:description" content="{summary}">',
             f'<meta property="og:url" content="{BASE}{output}">',
             f'<meta property="og:image" content="{BASE}assets/icon.png">',
             '<meta property="og:type" content="article">',
             '<meta name="twitter:card" content="summary">',
             '<link rel="stylesheet" href="docs.css">',
             f'<link rel="canonical" href="{BASE}{output}"></head><body>', header,
             '<main class="docs" id="content"><aside class="rail">',
             '<button class="menu" aria-expanded="false" aria-controls="contents"><svg aria-hidden="true" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M3 5h18M3 12h18M3 19h18"/></svg><span>On this page</span><svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="m6 9 6 6 6-6"/></svg></button>',
             '<div class="caption">On this page</div>', *nav,
             f'</aside><article class="article"><h1>{title}</h1>']
    opened = []
    for i, block in enumerate(source.strip().split('\n\n')):
        lines = block.splitlines()
        if block.startswith('##'):
            n, text = block.split(' ', 1)
            depth = len(n)
            while opened and opened[-1] >= depth:
                opened.pop()
                parts.append('</section>')
            opened.append(depth)
            key = slug(text)
            if output == "guide.html" and key == "make-it-your-default":
                parts.append('<span id="save-for-future-chats" class="old-link"></span>')
            parts.append(f'<section aria-labelledby="{key}"><h{depth} id="{key}" tabindex="-1">{escape(text)}</h{depth}>')
            if output == "guide.html" and key in ("make-it-your-default", "api-and-project-defaults"):
                full = key == "api-and-project-defaults"
                field = "full" if full else "short"
                label = "full instructions" if full else "instructions"
                path = "prompts/system.txt" if full else "chatgpt.txt"
                data = escape(read(ROOT / path).strip(), quote=False)
                parts.append(f'<div class="quick-copy"><button class="secondary" data-copy="{field}">Copy {label}</button>'
                             f'<details><summary>Read {label}</summary><textarea id="{field}" aria-label="{label}" readonly>{data}</textarea></details></div>')
        elif block.startswith('```'):
            require(lines[-1] == '```', 'Unclosed code block')
            code = escape('\n'.join(lines[1:-1]))
            if output == "guide.html" and key == "try-it-once":
                # A phone's clipboard holds a single item. Copy the complete trial in one tap.
                question = '\n'.join(lines[1:-1])
                trial = escape(read(ROOT / 'chatgpt.txt').strip() + '\n\n' + question, quote=False)
                parts.append(f'<blockquote>{code}</blockquote><div class="quick-copy">'
                             '<button class="secondary" data-copy="trial">Copy note and question</button>'
                             '<details><summary>See both together</summary>'
                             f'<textarea id="trial" aria-label="One-chat trial" readonly>{trial}</textarea></details></div>')
                continue
            parts.append(f'<div class="snippet"><pre><code id="snippet-{i}">{code}</code></pre>'
                         f'<button data-copy="snippet-{i}" aria-label="Copy snippet"><svg aria-hidden="true" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><rect x="8" y="8" width="12" height="13" rx="2"/><path d="M15 5V4a1 1 0 0 0-1-1H5a2 2 0 0 0-2 2v10c0 1.1.9 2 2 2h.5"/></svg></button></div>')
        elif block.startswith('|'):
            parts.append('<div class="scroll" tabindex="0" role="region" aria-label="Scrollable table"><table>')
            for number, line in enumerate(lines):
                if number == 1:
                    continue
                tag = 'th' if number == 0 else 'td'
                cells = [f'<{tag}>{inline(c.strip())}</{tag}>' for c in line.strip('|').split('|')]
                parts.append('<tr>' + ''.join(cells) + '</tr>')
            parts.append('</table></div>')
        elif block.startswith(('- ', '1. ')):
            tag = 'ol' if block.startswith('1.') else 'ul'
            parts.append(f'<{tag}>')
            for line in lines:
                parts.append('<li>' + inline(line.split(' ', 1)[1]) + '</li>')
            parts.append(f'</{tag}>')
        else:
            parts.append('<p>' + inline(block) + '</p>')
    parts.extend('</section>' for _ in opened)
    parts += ['</article></main>', '<footer>'+footer+'</footer>',
              '<div role="status" aria-live="polite" id="notice"></div>',
              '<script src="site.js"></script><script src="docs.js"></script></body></html>']
    return '\n'.join(parts) + '\n'


class References(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links, self.ids = [], set()

    def handle_starttag(self, tag, pairs):
        attrs = dict(pairs)
        if 'id' in attrs:
            require(attrs['id'] not in self.ids, 'Duplicate id ' + attrs['id'])
            self.ids.add(attrs['id'])
        if tag in ('a', 'script', 'link', 'img'):
            link = attrs.get('href', attrs.get('src', ''))
            if link:
                self.links.append(link)


def build_guides(site):
    landing = read(ROOT / 'index.html')
    entries = "".join(f"<url><loc>{BASE}{path}</loc></url>\n" for path in ("", "try.html", *PAGES))
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
           + entries + '</urlset>\n')
    (site / "sitemap.xml").write_bytes(xml.encode())
    for output, doc in PAGES.items():
        page = render(read(ROOT / doc), landing, output)
        (site / output).write_bytes(page.encode())


def verify_links(site):
    pages = {}
    for path in site.glob('*.html'):
        parser = References()
        source = read(path)
        parser.feed(source)
        target = BASE + ("" if path.name == "index.html" else path.name)
        require(source.count("<h1") == 1 and f'<link rel="canonical" href="{target}">' in source
                and f'<meta property="og:url" content="{target}">' in source
                and '<meta name="description" content="' in source and '<meta property="og:image"' in source,
                f"Missing public page metadata in {path}")
        if path.name == "index.html":
            data = json.loads(source.split('<script type="application/ld+json">', 1)[1].split("</script>", 1)[0])
            spec = json.loads(read(ROOT / 'plugin.json'))
            require(data["url"] == spec["homepage"] and data["codeRepository"] == spec["repository"]
                    and data["author"]["name"] == spec["author"]["name"], "Incorrect public project details")
        pages[path.name] = parser
    for doc in ("README.md", "SUPPORT.md", "CONTRIBUTING.md", "CHANGELOG.md", "ACCESSIBILITY.md"):
        refs = References()
        refs.links = re.findall(r'https://mqsethar[.]github[.]io/spare-me/[^)\s"<>]*', read(ROOT / doc))
        pages[doc] = refs
    for name, page in pages.items():
        for link in page.links:
            raw = link.removeprefix(BASE)
            url = urlsplit(raw)
            if url.scheme == 'https':
                require('github.com/MQSethar/spare-me/blob/' not in raw or not url.path.endswith('.md'), f'Doc redirect {raw}')
                continue
            require(not url.scheme and not url.netloc and '..' not in url.path.split('/'), f'Bad URL {raw}')
            target = 'index.html' if url.path in ('.', './') or (link.startswith(BASE) and not url.path) else url.path or name
            require((site / target).is_file(), f'Broken link in {name}: {link}')
            if url.fragment:
                require(target in pages and url.fragment in pages[target].ids, f'Bad fragment {link}')
    print('OK. Checked site links in guides, repository docs and HTML pages.')
