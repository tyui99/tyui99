"""Update only the marked star links in both profile translations."""
import os
import re
import json
from pathlib import Path
from urllib.request import Request, urlopen

slot = re.compile(r'<!-- stars:([\w.-]+/[\w.-]+) -->.*?<!-- /stars -->')
counts = {}


def render(match):
    repo = match[1]
    if repo not in counts:
        request = Request(f'https://api.github.com/repos/{repo}')
        if os.getenv('GH_TOKEN'):
            request.add_header('Authorization', 'Bearer ' + os.environ['GH_TOKEN'])
        with urlopen(request, timeout=20) as response:
            counts[repo] = json.load(response)['stargazers_count']
    count = counts[repo]
    link = ''
    if count > 10:
        number = f'{count / 1000:.1f}k' if count >= 1000 else str(count)
        label = ''
        if repo == 'cngpu/cngpu.github.io':
            label = '官网 ' if page.name == 'README.md' else 'Website '
        elif repo == 'sgl-project/sglang-omni':
            label = '上游 ' if page.name == 'README.md' else 'Upstream '
        link = f' · <a href="https://github.com/{repo}/stargazers">{label}★ {number}</a>'
    return f'<!-- stars:{repo} -->{link}<!-- /stars -->'


for page in (Path('README.md'), Path('README.en.md')):
    page.write_text(slot.sub(render, page.read_text()))
