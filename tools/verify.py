"""Check the published roadmap and local site references with the standard library."""
import graphlib
import json
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit


def check(plan):
    deps = {key: item['needs'] for key, item in plan.items()}
    ordered = list(graphlib.TopologicalSorter(deps).static_order())
    if set(ordered) != set(deps) or len(deps) != 29:
        raise ValueError('Unknown or missing work package')
    if sum(map(len, deps.values())) != 66:
        raise ValueError('Review changes to the dependency count')
    if {key for key, needs in deps.items() if not needs} != {'W01', 'W02', 'W03'}:
        raise ValueError('Unexpected starting point')
    issues = [item['issue'] for item in plan.values()]
    if len(set(issues)) != len(issues) or any(type(i) is not int or i < 1 for i in issues):
        raise ValueError('Missing or duplicate issue')
    ancestors = {}
    for key in ordered:
        if len(set(deps[key])) != len(deps[key]):
            raise ValueError('Repeated dependency')
        ancestors[key] = set(deps[key]).union(*(ancestors[k] for k in deps[key]))
    if ancestors['W19'] != {f'W{i:02}' for i in range(1, 19)}:
        raise ValueError('The first release needs all core work and no extensions')


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.refs = []
        self.preview = {}

    def handle_starttag(self, tag, attrs):
        fields = dict(attrs)
        if tag == 'link' and fields.get('rel') == 'canonical':
            self.record('canonical', fields.get('href'))
        if tag == 'meta':
            for attr, value in attrs:
                if attr in ('name', 'property') and not (value or '').strip():
                    raise ValueError(f'Empty meta attribute: {attr}')
            key = fields.get('property') or fields.get('name', '')
            if key.startswith(('og:', 'twitter:')):
                self.record(key, fields.get('content'))
        for name, value in attrs:
            if name == 'id':
                if value in self.ids:
                    raise ValueError(f'Duplicate section {value}')
                self.ids.add(value)
            if name in ('href', 'src'):
                self.refs.append(urlsplit(value))

    def record(self, key, value):
        if key in self.preview or not value or not value.strip():
            raise ValueError(f'Duplicate or empty preview field: {key}')
        self.preview[key] = value

    def verify(self):
        home = 'https://lusoris.github.io/BeaverFever/'
        image = 'art/preview.png'
        expected = {'canonical': home, 'og:url': home, 'og:image': home + image,
                    'og:type': 'website', 'twitter:card': 'summary_large_image'}
        for key, value in expected.items():
            if self.preview.get(key) != value:
                raise ValueError(f'Unexpected preview field: {key}')
        for key in ('og:title', 'og:description', 'og:image:alt'):
            if key not in self.preview:
                raise ValueError(f'Missing preview field: {key}')
        if not (Path('docs') / image).is_file():
            raise ValueError(f'Missing preview file: {image}')
        for ref in self.refs:
            if ref.scheme == 'https':
                continue
            if ref.fragment and ref.fragment not in self.ids:
                raise ValueError(f'Missing section {ref.fragment}')
            if ref.path and ref.path != './' and not (Path('docs') / ref.path).is_file():
                raise ValueError(f'Missing file {ref.path}')


if __name__ == '__main__':
    data = Path('docs/plan.json').read_text(encoding='utf-8')
    check(json.loads(data))
    for node, new in [('W19', 'W20'), ('W04', 'W19'), ('W04', 'missing')]:
        changed = json.loads(data)
        changed[node]['needs'][0] = new
        try:
            check(changed)
        except ValueError:
            continue
        raise RuntimeError(f'Invalid dependency accepted for {node}')
    page = Links()
    page.feed(Path('docs/index.html').read_text(encoding='utf-8'))
    page.close()
    page.verify()
    print('Roadmap, negative examples and local page links passed.')
