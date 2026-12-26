"""Update only the marked star links in both profile translations."""
import os
import re
import json
from pathlib import Path
from urllib.request import Request, urlopen

slot = re.compile(r'<!-- stars:([\w.-]+/[\w.-]+) -->.*?<!-- /stars -->')
counts = {}
icons = Path('assets/star-counts')
icons.mkdir(exist_ok=True)
used = set()


def star_icon(number):
    icon = icons / f'{number}.svg'
    used.add(icon)
    width = 22 + 8 * len(number)
    icon.write_text(f"""<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="16" viewBox="0 0 {width} 16">
<style>svg{{color:#59636e}} @media(prefers-color-scheme:dark){{svg{{color:#9198a1}}}}</style>
<path transform="translate(1 2.3) scale(.875)" d="M8 1.1 10.15 5.5 15 6.2 11.5 9.62 12.32 14.45 8 12.17 3.68 14.45 4.5 9.62 1 6.2 5.85 5.5Z" fill="none" stroke="currentColor" stroke-width="1.35" stroke-linejoin="round"/>
<text x="20" y="14" fill="currentColor" font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Arial,sans-serif" font-size="13">{number}</text>
</svg>
""")
    return icon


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
        link = f' &nbsp;<sub><a href="https://github.com/{repo}/stargazers"><img src="{star_icon(number)}" alt="{number} stars" height="16"></a></sub>'
    return f'<!-- stars:{repo} -->{link}<!-- /stars -->'


for page in (Path('README.md'), Path('README.zh-CN.md')):
    page.write_text(slot.sub(render, page.read_text()))

for icon in icons.glob('*.svg'):
    if icon not in used and re.fullmatch(r'[0-9]+(?:[.][0-9]k)?', icon.stem):
        icon.unlink()
