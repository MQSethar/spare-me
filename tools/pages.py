"""Build the project's short guides from a deliberately small Markdown subset."""

from html import escape
from html.parser import HTMLParser
import re
from urllib.parse import urlsplit

from check import ROOT, read, require

BASE = 'https://mqsethar.github.io/spare-me/'
PAGES = {'guide.html': 'HOW-TO-USE.md', 'research.html': 'docs/answers.md',
         'publish.html': 'docs/publish.md'}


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
    header = landing.split('<body>')[1].split('<main>')[0]
    footer = landing.split('<footer')[1].split('</footer>')[0]
    parts = [start, f'<title>{title} · Spare Me</title>',
             f'<link rel="canonical" href="{BASE}{output}"></head><body>', header,
             '<main><article class="article">',
             f'<h1>{title}</h1>']
    toc = [f'<a href="#{slug(t)}">{escape(t)}</a>' for t in re.findall('^## (.+)$', source, re.M)]
    for i, block in enumerate(source.strip().split('\n\n')):
        lines = block.splitlines()
        if block.startswith('##'):
            n, text = block.split(' ', 1)
            key = slug(text)
            parts.append(f'<h{len(n)} id="{key}">{escape(text)}</h{len(n)}>')
        elif block.startswith('```'):
            require(lines[-1] == '```', 'Unclosed code block')
            parts.append('<pre><code>' + escape('\n'.join(lines[1:-1])) + '</code></pre>')
        elif block.startswith('|'):
            parts.append('<div class="scroll"><table>')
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
        if i == 0:
            parts.append('<nav class="toc" aria-label="Contents">' + ''.join(toc) + '</nav>')
    parts.append('</article></main><footer' + footer + '</footer></body></html>')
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
    for output, doc in PAGES.items():
        page = render(read(ROOT / doc), landing, output)
        (site / output).write_bytes(page.encode())


def verify_links(site):
    pages = {}
    for path in site.glob('*.html'):
        parser = References()
        parser.feed(read(path))
        pages[path.name] = parser
    for doc in ("README.md", "SUPPORT.md", "CONTRIBUTING.md", "CHANGELOG.md", "ACCESSIBILITY.md", "DISTRIBUTION.md"):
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
