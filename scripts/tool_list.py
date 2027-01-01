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


def tags(item, packages):
    slug = item.get('id', '')
    package = packages.get(slug, {})
    commands = package.get('commands', {})
    filenames = [Path(p).stem for p in commands.values()]
    parts = [slug, item.get('access', ''), item.get('version', ''),
             item.get('keywords', ''), *commands, *filenames]
    return ' '.join(x for x in parts if x)


def search(words, windows=False):
    """Search the same names, tasks, versions and command aliases as the index."""
    import re
    import unicodedata

    def normalize(value):
        text = ''.join(c for c in unicodedata.normalize('NFKD', value)
                       if not unicodedata.combining(c)).lower()
        return re.sub(r'[\W_]+', ' ', re.sub(r'\.exe\b', '', text).replace('+', 'plus').replace('#', 'sharp')).strip()

    tokens = normalize(words).split()
    ignored = 'a an and for from how i in is me my of on the to with'.split()
    terms = [w for w in tokens if w not in ignored] or tokens
    data = directory()
    packages = {r['slug']: r for r in json.loads(
        (REPO / 'catalog/fmhy-package-lock.json').read_text(encoding='utf-8'))['packages']}
    rows = list(data['tools'])
    if not windows:
        rows.extend(data['dependencies'] + data['resources'])
        for field, category in [('original_workflows', 'Workflow'), ('related_projects', 'Project')]:
            rows.extend(dict(t, category=category) for t in data[field])
    for item in rows:
        parts = [item['name'], item['purpose'], item['category'], tags(item, packages)]
        if item.get('access') in ('package', 'included') and item['category'] != 'Dependency':
            parts.append('Windows')
        parts = [normalize(p) for p in parts]
        keys = ' '.join(p + ' ' + p.replace(' ', '') for p in parts)
        if all(term in keys for term in terms):
            yield item


def page(lock, paths, legacy=False):
    data = directory()
    packages = {r['slug']: r for r in lock['packages']}
    if data['updated_on'] != lock['recorded_on']:
        raise ValueError('Mixed toolkit releases')
    groups = []
    categories = []
    for field in ('tools', 'dependencies', 'resources', 'original_workflows', 'related_projects'):
        def category(t):
            if field == 'dependencies':
                return 'Runtimes'
            if field == 'original_workflows':
                return 'Made by candlestick'
            if field == 'related_projects':
                return 'Related projects'
            return t['category']

        for section, block in groupby(data[field], category):
            if section not in categories:
                categories.append(section)
            title = section + (' resources' if field == 'resources' else '')
            groups.append((field, section, title, list(block)))
    labels = {'web': 'Web', 'separate': 'Separate', 'python': 'Python',
              'included': 'With FFmpeg', 'original_workflows': 'Workflow',
              'related_projects': 'Project', 'dependencies': 'Runtime'}
    data_rows = []
    for field, section, heading, items in groups:
        rows = []
        for item in items:
            key = item.get('id', '')
            version = item.get('version', '')
            spec = packages.get(key)
            if spec and spec['version'] != version:
                raise ValueError('Mixed versions for ' + key)
            commands = list(spec['commands']) if spec else []
            command = commands[0] if commands else ('dotnet' if spec else key)
            kind = item.get('access', field) if field != 'dependencies' else field
            if key == 'tripo':
                kind = 'optional'
            if key == 'ffmpeg-legacy':
                command = None
            label = labels.get(kind, 'Optional' if kind == 'optional' else '')
            if kind in ('optional', 'separate') and paths.get(key):
                label = 'Local'
            if version and kind != 'included':
                label = (label + ' ' + version).strip()
            tooltip = ' · '.join(commands or ([key] if kind in ('included', 'optional') else []))
            local = paths.get(command) if command else None
            lines = []
            if tooltip:
                lines.append('<code>' + escape(tooltip) + '</code>')
            if local:
                lines.append('<span class="path">' + escape(local) + '</span>')
            note = escape(label)
            if lines:
                note = '<details><summary>' + note + '</summary>' + ''.join(lines) + '</details>'
            url = item.get('url') or (SOURCE + item['guide'] if item.get('guide') else None)
            name = escape(item['name'])
            title = f'<a href="{web_url(url)}">{name}</a>' if url else f'<b>{name}</b>'
            meta = escape(tags(item, packages), quote=True)
            rows.append(f'<li>{title}<span class="purpose" data-kind="{escape(kind, quote=True)}" '
                        f'data-terms="{meta}">{escape(item["purpose"])}</span><small>{note}</small></li>')
        data_rows.append(f'<section data-scope="{field}" data-category="{escape(section, quote=True)}">'
                         f'<h2>{escape(heading)} <span>{len(items)}</span></h2><ul>' +
                         '\n'.join(rows) + '</ul></section>')
    options = ''.join('<option>' + escape(c) + '</option>' for c in categories)
    if paths:
        extra = '<a href="Launch/">App shortcuts</a>'
        hint = 'Expand a version to see its commands and local file path.'
        if legacy:
            extra += ' <a href="Web%20Links/">Bookmarks</a> <a href="READ%20ME.txt">Read me</a>'
    else:
        extra = '<a href="docs/SETUP.md">Windows setup</a>'
        hint = 'Expand a version to see its commands. After setup, open apps\\Start Here.html for installed paths.'
    legend = (f"{len(data['tools'])} Windows tools · {len(data['resources'])} other resources · "
              f"{lock['recorded_on']}")
    return (r"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Creator Toolkit · candlestick</title>
<style>

:root{color-scheme:dark;--accent:#ff8749;--quiet:#b9b9c0;--rule:#303035;background:#0b0b0d;color:#f9f9fa;font:16px/1.47 system-ui,sans-serif}
*{box-sizing:border-box}body{max-width:1170px;margin:auto;padding:0 4% 4rem}
a{color:inherit;text-underline-offset:.24em;text-decoration:none}a:hover,button:hover{color:var(--accent);text-decoration:underline}
header,nav,.meta,.examples,.actions,.filters{display:flex;align-items:center;gap:.8rem 1.35rem;flex-wrap:wrap}
header{padding:1.3rem 0;border-bottom:1px solid var(--rule);justify-content:space-between;font-size:.9rem;font-weight:600}
.brand{font-weight:800;letter-spacing:.055em;display:flex;gap:.55rem;align-items:center}
.brand b{display:inline-grid;place-items:center;color:#111;background:#f7f7f8;width:1.95rem;height:1.95rem;font:700 1.1rem/1 monospace;clip-path:polygon(0 0,76% 0,100% 24%,100% 100%,24% 100%,0 76%)}
h1{font-size:clamp(2rem,4vw,2.7rem);line-height:1.12;margin:2.25rem 0 .65rem;letter-spacing:-.045em}
p{margin:.5rem 0;color:var(--quiet)}
h2{font-size:1.25rem;letter-spacing:-.02em;margin:1.65rem 0 .5rem}
h2 span,kbd{font:normal .82rem/1.4 Consolas,monospace;color:var(--quiet);margin-left:.28rem}
ul{list-style:none;margin:0;padding:0;border-top:1px solid #48484f}
li{display:grid;grid-template-columns:minmax(0,24fr) minmax(0,56fr) minmax(9rem,20fr);gap:1.4rem;align-items:baseline;padding:.8rem 0;border-bottom:1px solid var(--rule);overflow-wrap:anywhere}
li a{font-weight:620}li:hover{background:#141416}
small{font:normal .92rem/1.5 Consolas,monospace;text-align:right;color:var(--accent)}
summary{cursor:pointer}summary:hover{color:white}details[open]{text-align:left}code,.path{display:block;padding-top:.38rem;color:#e3e4e7;font:normal .82rem/1.45 Consolas,monospace}
.path{color:var(--quiet);user-select:all}
li:has(details[open]){grid-template-columns:minmax(0,24fr) minmax(0,76fr)}
li:has(details[open]) small{grid-column:2/-1;margin-top:-.9rem}
button{font:inherit;background:none;border:0;color:var(--accent);cursor:pointer;padding:0}
input,select{font:inherit;color:inherit;height:2.85rem;padding:0 .85rem;background:#141416;border:1px solid #424249;border-radius:7px;width:100%;min-width:0}
input[type=search]{padding-left:2.55rem}input::placeholder{color:#b4b5bb;opacity:1}
label{position:relative;min-width:0}label svg,kbd{position:absolute;top:50%;transform:translateY(-50%);pointer-events:none;color:var(--quiet)}label svg{left:.85rem}
kbd{right:.85rem;border:1px solid #48484c;border-radius:.2rem;padding:0 .35rem}input:focus+kbd,input:not(:placeholder-shown)+kbd{display:none}
.filters{display:grid;grid-template-columns:minmax(0,1fr) 13rem 13rem;gap:.65rem;margin-top:1.55rem}
.meta,.examples{font-size:.9rem;color:var(--quiet);margin-top:.75rem;gap:.45rem .95rem}
.meta{justify-content:space-between}.examples button{color:#f1f1f3;text-decoration:underline;text-decoration-color:#5f5f65;text-underline-offset:.25em}.examples button:hover{color:var(--accent)}
mark{color:inherit;background:#783916;border-radius:2px}
:focus-visible{outline:2px solid var(--accent);outline-offset:2px}#empty{padding:2rem 0}
[hidden]{display:none!important}
@media(max-width:820px){.filters{grid-template-columns:repeat(2,minmax(0,1fr))}.filters label{grid-column:1/-1}kbd{display:none}nav{gap:.5rem .9rem}select{padding:0 .5rem;font-size:.88rem;text-overflow:ellipsis}}
@media(max-width:700px){header{padding:.85rem 0;font-size:.84rem}body{padding-inline:5%}h1{margin-top:1.3rem}p{font-size:.94rem}
li,li:has(details[open]){grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:.3rem .65rem}
li .purpose{grid-area:2/1/3/3}li:has(details[open]) small{grid-column:1/-1;margin-top:0}.examples,.meta{font-size:.85rem}small{font-size:.84rem}.filters{gap:.55rem}}
</style></head><body>
<header><a class="brand" href="https://yandleyick.com/"><b>yy</b>CANDLESTICK</a><nav>
<a href="https://yandleyick.com/creator-toolkit/#search">Online index</a>
<a href="https://github.com/yandleyick/candlestick-creator-toolkit">GitHub</a>""" + extra + r"""</nav></header>
<h1>Creator Toolkit</h1><p>""" + escape(legend) + r"""</p>
<div class="controls" hidden>
<div class="filters" role="search" aria-label="Search the toolkit">
<label><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="10" cy="10" r="7"/><path d="M15 15L22 22"/></svg>
<input id="search" type="search" placeholder="Search tools, tasks or commands" aria-label="Search tools, tasks or commands" aria-controls="results" aria-keyshortcuts="/ Control+k Meta+k" spellcheck="false" autocomplete="off"><kbd aria-hidden="true">/</kbd></label>
<select id="category" aria-label="Category"><option value="">All categories</option>""" + options + r"""</select>
<select id="scope" aria-label="Show"><option value="">All entries</option><option value="tools">Windows tools</option><option value="resources">Other resources</option><option value="web">Web resources</option><option value="python">Python packages</option><option value="separate">Separate installs</option><option value="optional">Optional installs</option><option value="dependencies">Runtimes</option><option value="original_workflows">My workflows</option><option value="related_projects">Related projects</option><option value="extra">All other entries</option></select></div>
<div class="examples"><span>Try</span><button>Screen recorder</button><button>Subtitles</button><button>Denoise</button><button>Upscale</button></div>
<div class="meta" hidden><output role="status" aria-live="polite"></output><button id="clear">Clear filters</button></div>
<p id="empty" hidden>No matches. Try a shorter term or clear the filters.</p>
</div>
<p>""" + escape(hint) + r"""</p>
<main id="results">""" + '\n'.join(data_rows) + r"""</main>
<script>
(()=>{
'use strict'
const normalize = text => String(text).normalize('NFKD').replace(/\p{Mark}/gu,'').toLowerCase()
  .replace(/\.exe\b/g,'').replace(/[^\p{L}\p{N}+#]+/gu,' ').trim()
const common = new Set('a an and for from how i in is me my of on the to with'.split(' '))
function searchTerms(raw) {
  const tokens = normalize(raw).split(/\s+/).filter(Boolean)
  const main = tokens.filter(x=>!common.has(x))
  return main.length ? main : tokens
}
function searchKeys(...parts) {
  return parts.map(normalize).map(s=>s+' '+s.replaceAll(' ','')).join(' ')
}
function paintMatch(el, tokens) {
  const original = el.textContent
  const needles = tokens.filter(t=>t.length>1)
  if (!needles.length) {
    if(el.childElementCount)el.textContent=original
    return
  }
  const lower=original.toLowerCase()
  let start=0
  const output=[]
  while(start<lower.length) {
    let best=-1, size=0
    for(const term of needles) {
      const at=lower.indexOf(term,start)
      if(at>=0 && (best===-1 || at<best || (at===best && term.length>size))) {
        best=at
        size=term.length
      }
    }
    if(best<0)break
    if(best>start)output.push(original.slice(start,best))
    const mark=document.createElement('mark')
    mark.textContent=original.slice(best,best+size)
    output.push(mark)
    start=best+size
  }
  if(start===0 && !el.childElementCount)return
  if(start<original.length)output.push(original.slice(start))
  el.replaceChildren(...output)
}
const $=s=>document.querySelector(s)
const input=$('#search'),scope=$('#scope'),category=$('#category')
const sections=[...document.querySelectorAll('section')].map(block=>{
  const rows=[...block.querySelectorAll('li')].map(row=>{
    const name=row.firstElementChild, purpose=row.querySelector('.purpose')
    const words=searchKeys(block.dataset.category,block.dataset.scope==='tools'?'Windows':'',
      name.textContent,purpose.textContent,purpose.dataset.terms,row.querySelector('summary')?.textContent||'')
    return {row,name,purpose,words,kind:purpose.dataset.kind}
  })
  return {block,rows,counter:block.querySelector('h2 span')}
})
function filter(){
  const terms=searchTerms(input.value)
  let hits=0
  for(const {block,rows,counter} of sections){
    let found=0
    const sectionMatches=!category.value||category.value===block.dataset.category
    for(const {row,name,purpose,words,kind} of rows){
      const visible=scope.value==='extra'?block.dataset.scope!=='tools'
        : !scope.value||scope.value===block.dataset.scope||scope.value===kind
      row.hidden=!(sectionMatches && visible && terms.every(word=>words.includes(word)))
      if(!row.hidden){
        found++
        paintMatch(name,terms)
        paintMatch(purpose,terms)
      }
    }
    counter.textContent=found
    block.hidden=found===0
    hits+=found
  }
  $('.examples').hidden=Boolean(input.value||scope.value||category.value)
  $('.meta').hidden=!$('.examples').hidden
  $('output').textContent=hits+(hits===1?' result':' results')
  $('#empty').hidden=hits!==0
}
function focusSearch(){input.focus();input.select()}
function reset(){input.value=scope.value=category.value='';filter();focusSearch()}
for(const field of [input,scope,category])field.addEventListener('input',filter)
for(const field of [scope,category])field.addEventListener('change',filter)
$('#clear').addEventListener('click',reset)
for(const b of document.querySelectorAll('.examples button'))b.addEventListener('click',()=>{
  input.value=b.textContent;filter();focusSearch()
})
document.addEventListener('keydown',e=>{
  if(e.defaultPrevented||e.isComposing||e.altKey)return
  if((e.key==='/'&&!e.ctrlKey&&!e.metaKey&&!e.target.matches('input,select,textarea,[contenteditable]'))||
    (e.key.toLowerCase()==='k'&&(e.ctrlKey||e.metaKey))){
    e.preventDefault();focusSearch()
  }else if(e.key==='Escape'&&e.target===input){e.preventDefault();reset()}
})
$('.controls').hidden=false
filter()
})()
</script></body></html>
""")


if __name__ == '__main__':
    import argparse
    import sys
    sys.stdout.reconfigure(errors="replace")
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--write-index', action='store_true', help='Regenerate index.html from this catalog')
    cli.add_argument('--windows', action='store_true', help='Show only the 150 Windows tools')
    cli.add_argument('terms', nargs='*', help='Tool names, commands, tasks or versions')
    args = cli.parse_args()
    if args.write_index:
        lock = json.loads((REPO / 'catalog/fmhy-package-lock.json').read_text(encoding='utf-8'))
        (REPO / 'index.html').write_text(page(lock, {}), encoding='utf-8', newline='\n')
    else:
        results = list(search(' '.join(args.terms), args.windows))
        for item in results:
            fields = [item['name'], item.get('version', ''), item.get('id', ''), item['purpose']]
            text = ' | '.join(field for field in fields if field)
            print(text)
        print(f'{len(results)} result' + ('' if len(results) == 1 else 's'))
