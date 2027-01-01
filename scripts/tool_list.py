"""Build the offline directory from the same records as the public list."""
from html import escape
from itertools import groupby
import json
from pathlib import Path
from urllib.parse import urlsplit

REPO = Path(__file__).resolve().parents[1]
GITHUB = 'https://github.com/yandleyick/candlestick-creator-toolkit'
SOURCE = GITHUB + '/blob/main/'


def directory():
    return json.loads((REPO / 'catalog/tools.json').read_text(encoding='utf-8'))


def all_entries(data):
    return [*data['tools'], *data['dependencies'], *data['resources']]


def web_url(url):
    if any(ord(c) < 32 for c in url) or urlsplit(url).scheme != 'https' or not urlsplit(url).netloc:
        raise ValueError('Invalid catalog link')
    return escape(url, quote=True)


def page(lock, paths, legacy=False):
    data = directory()
    packages = {r['slug']: r for r in lock['packages']}
    if data['updated_on'] != lock['recorded_on']:
        raise ValueError('Mixed toolkit releases')
    groups = []
    names = {'Images': 'Images', 'Dependency': 'Runtimes'}
    for section, group in groupby(all_entries(data), lambda t: t['category'] if t['access'] in ('package', 'included') else 'More · ' + t['category']):
        items = []
        for item in group:
            key, version = item['id'], item.get('version', '')
            spec = packages.get(key)
            if spec and spec['version'] != version:
                raise ValueError('Mixed versions for ' + key)
            labels = {'web': 'Web', 'separate': 'Separate', 'python': 'Python',
                      'package': version, 'included': 'With FFmpeg'}
            label = labels[item['access']]
            command = next(iter(spec['commands']), None) if spec else key
            if spec and not command:
                command = 'dotnet'
            if not spec and key in paths and item['access'] == 'separate':
                label = 'Local'
            if item['access'] in ('python', 'separate') and version:
                label += ' · ' + version
            if key == 'ffmpeg-legacy':
                command = None
            commands = list(spec['commands']) if spec else []
            items.append((item['name'], item['purpose'], item['url'], label, command, commands))
        groups.append((names.get(section, section), items))
    for field, heading, label in [('original_workflows', 'Made by candlestick', 'Workflow'),
                                   ('related_projects', 'Related projects', 'Project')]:
        items = [(t['name'], t['purpose'], t.get('url') or (SOURCE + t['guide'] if t.get('guide') else None), label, None, [])
                 for t in data.get(field, [])]
        if items:
            groups.append((heading, items))
    data_rows = []
    for section, items in groups:
        rows = []
        for name, purpose, url, label, key, commands in items:
            note = ''
            if key and paths.get(key):
                opt = ' · '.join(commands or [key])
                note = ('<details><summary>' + escape(label) + '</summary><code>' +
                        escape(opt) + '</code><br>' + escape(paths[key]) + '</details>')
            else:
                note = escape(label)
            title = f'<a href="{web_url(url)}">{escape(name)}</a>' if url else f'<b>{escape(name)}</b>'
            rows.append(f'<li>{title}<span>{escape(purpose)}</span><small>{note}</small></li>')
        scope = 'tools' if section in {t['category'] for t in data['tools']} else 'extra'
        data_rows.append('<section data-scope="'+scope+'"><h2>'+escape(section)+'</h2><ul>'+'\n'.join(rows)+'</ul></section>')
    extra = '<a href="Launch/">App shortcuts</a> '
    if legacy:
        extra += '<a href="Web%20Links/">Bookmarks</a> <a href="READ%20ME.txt">Read me</a>'
    legend = (f"{len(data['tools'])} Windows tools · {len(data['resources'])} other resources · "
              f"{lock['recorded_on']}")
    return ("""<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Creator Toolkit · candlestick</title>
<style>
:root{color-scheme:dark;background:#0f1012;color:#eee;font:16px/1.55 system-ui,sans-serif}
body{max-width:1050px;margin:clamp(20px,4vw,58px) auto;padding:0 5% 3rem}
h1{font-size:clamp(32px,5vw,50px);line-height:1.1;margin:0;letter-spacing:-.04em}
h2{font-size:1.35rem;margin:2rem 0 .4rem}
p,small{color:#bfc3ca}p{margin:.6rem 0}a{color:#a8ceff;text-underline-offset:.22em}
nav{display:flex;gap:.4rem 1.2rem;flex-wrap:wrap;margin:1.1rem 0}
ul{list-style:none;margin:0;padding:0;border-top:1px solid #50535a}
li{display:grid;grid-template-columns:1.25fr 2.9fr 1fr;gap:1rem;padding:.7rem 0;border-bottom:1px solid #30343a;overflow-wrap:anywhere}
li a{font-weight:600;text-decoration:none}a:hover{text-decoration:underline}
summary{cursor:pointer}summary:hover{color:white}input,select{box-sizing:border-box;font:inherit;color:inherit;padding:.55rem .75rem;background:#181b20;border:1px solid #565b66;border-radius:6px;width:min(100%,32rem)}
select{width:auto;max-width:100%;margin:.5rem 0}details[open]{font-size:.85rem}code{color:#a8ceff}output{display:block;color:#bfc3ca}
[hidden]{display:none!important}
@media(max-width:720px){li{grid-template-columns:1.5fr 1fr;gap:.25rem 1rem}li span{grid-area:2/1/3/3}small{text-align:right}small:has(details[open]){grid-column:1/3;text-align:left}}
</style><body><h1>Creator Toolkit</h1><p>""" + escape(legend) + """</p><nav>
<a href="https://yandleyick.com/creator-toolkit/">Online list</a>
<a href=""" + '"' + GITHUB + '"' + """>GitHub</a>
<a href=""" + '"' + SOURCE + 'docs/SETUP.md"' + """>Setup</a> """+extra+"""</nav>
<p>Choose a name to visit the project. Expand a version to see the local command and file path.</p>
<input id="search" type="search" placeholder="Find a tool or task" aria-label="Find a tool or task" hidden>
<select id="scope" aria-label="Show" hidden><option value="">All entries</option><option value="tools">Windows tools</option><option value="extra">Other resources and projects</option></select>
<output aria-live="polite"></output><main>""" + '\n'.join(data_rows) + """</main>
<script>
const input=document.querySelector('input'), output=document.querySelector('output')
const sections=[...document.querySelectorAll('section')]
const scope=document.querySelector('#scope')
input.hidden=scope.hidden=false
function filter(){
 const query=input.value.trim().toLowerCase().split(/\\s+/)
 let hits=0
 for(const block of sections){
  let found=0
  for(const row of block.querySelectorAll('li')){
   const key=(block.querySelector('h2').textContent+' '+row.textContent).toLowerCase()
   row.hidden=(scope.value && scope.value!==block.dataset.scope)||!query.every(word=>key.includes(word))
   if(!row.hidden) found++
  }
  block.hidden=found===0
  hits+=found
 }
 output.textContent=input.value.trim() || scope.value ? (hits===1?'1 result':hits+' results') : ''
}
input.addEventListener('input',filter)
scope.addEventListener('change',filter)
</script></body></html>
""")
