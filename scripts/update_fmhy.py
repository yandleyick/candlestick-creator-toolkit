"""Upgrade an existing FMHY launcher while keeping the old applications intact."""
import argparse
from html import escape
import re
import tool_list
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

from install_windows import LOCK, REPO, shortcuts


def read(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))


def write(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def catalog_files(root, pending, release, lock, paths, links=None):
    catalog = read(root / 'catalog.json')
    public = tool_list.directory()
    tools = {item['id']: item for item in tool_list.all_entries(public)}
    packages = {item['slug']: item for item in lock['packages']}
    previous = {item['slug']: item for item in catalog['selected']}
    if not previous or not previous.keys() <= packages.keys():
        raise ValueError('Unexpected local packages. Use a standalone install to keep custom packages.')
    if not packages.keys() <= tools.keys():
        raise ValueError('Package missing from tool directory')
    installed = {item['slug']: item for item in catalog['existing'] if item['slug'] not in packages}
    bookmarks = {item['url']: item for item in catalog['bookmarks']}
    added_links = []
    resources = []
    for k, t in tools.items():
        source = t.get('discovery_source', t['url'])
        if k in packages:
            package = packages[k]
            first = next(iter(package['commands']), None)
            row = previous.setdefault(k, {'slug': k})
            row.update(name=t['name'], category=t['category'], reason=t['purpose'], source=source,
                       origin='FMHY selection' if 'fmhy.net/' in source else 'Creator Toolkit',
                       version=package['version'], url=package['source'],
                       checksum=package['checksum_status'], status='Unpacked',
                       path=paths[first] if first else str(release / k),
                       verification='Archive verified against the package lock before extraction.')
        elif t['access'] == 'web':
            if t['url'] not in bookmarks:
                added_links.append(t)
            bookmarks[t['url']] = dict(name=t['name'], category=t['category'], reason=t['purpose'],
                                        source=source, url=t['url'], status='Web link saved')
        elif k in paths and t['access'] == 'separate' and Path(paths[k]).is_file():
            row = installed.setdefault(k, {'slug': k})
            row.update(name=t['name'], category=t['category'], reason=t['purpose'], path=paths[k],
                       status='Already present', url=t['url'], source='Local application',
                       verification='Command path checked on this PC.')
            if k == 'tripo' and Path(paths[k]).is_relative_to(release):
                row.update(version=t['version'], status='Optional install', source='Locked npm dependencies')
            if links and k in links:
                row['version'] = links[k].get('version', '')
        else:
            resources.append(t)
    catalog.update(selected=list(previous.values()), existing=list(installed.values()),
                   bookmarks=list(bookmarks.values()), resources=resources,
                   original_workflows=public['original_workflows'], related_projects=public.get('related_projects', []),
                   scope='Creator Toolkit for Windows. The original source index is retained for reference.',
                   selection_basis='Editing, recording, restoration, game capture and development.')
    current = {t['name'].lower(): t for t in [*previous.values(), *installed.values(), *bookmarks.values()]}
    for alias, key in [('handbrake', 'handbrake'), ('git', 'git'), ('node.js', 'node')]:
        if key in previous:
            current[alias] = previous[key]
    catalog['named_skips'] = [t for t in catalog.get('named_skips', []) if t['name'].lower() not in current]
    for item in catalog.get('source_catalog', []):
        hit = current.get(item['name'].strip().lower())
        if hit and (item['url'] == hit.get('url') or
                    item['source'] == hit.get('source') or
                    item['name'].lower() in {'blender', 'handbrake', 'mkvtoolnix', 'vlc'}):
            item.update(status=hit['status'], reason=hit['reason'], review_level='Included in this directory.')
    skipped = [t for t in catalog.get('source_catalog', []) if t['status'] == 'Skipped']
    stats = catalog['stats']
    deps = sum(t['category'] == 'Dependency' for t in previous.values())
    stats.update(date=lock['recorded_on'], local_tools_added=len(packages)-deps,
                 dependency_packages=deps, existing_tools_linked=len(installed),
                 download_packages=len(packages), web_links_saved=len(bookmarks),
                 tools_and_resources=len(tools), windows_tools=len(public['tools']),
                 other_resources=len(public['resources']), skipped_link_records=len(skipped),
                 publisher_checksums_matched=sum(
                     x['checksum_status'] == 'matched publisher checksum' for x in packages.values()),
                 disk_bytes_before_reports=sum(p.stat().st_size for p in release.rglob('*') if p.is_file()))
    for key in ('checks_passed', 'help_responses'):
        stats.pop(key, None)
    write(pending / 'catalog.json', catalog)
    if skipped:
        write(pending / 'skipped-tools.json', skipped)
        notes = ['Deferred at initial review · remaining entries on ' + lock['recorded_on'], '']
        for t in catalog['named_skips']:
            notes.extend([t['name'], '  '+t['reason'], ''])
        (pending / 'Skipped tools.txt').write_text('\n'.join(notes), encoding='utf-8')
    if added_links:
        web = pending / 'Web Links'
        web.mkdir(exist_ok=True)
        for t in added_links:
            name = re.sub(r'[^\w ().-]', '', t['name']).strip(' .') + '.url'
            tool_list.web_url(t['url'])
            if not (root / 'Web Links' / name).exists():
                (web / name).write_text('[InternetShortcut]\nURL='+t['url']+'\n', encoding='utf-8')
        original = root / 'bookmarks-import.html'
        if original.exists():
            html = original.read_text(encoding='utf-8-sig')
            at = html.lower().rfind('</dl>')
            if at >= 0:
                nodes = ''.join('<DT><A HREF="' + tool_list.web_url(t['url']) + '">' +
                                escape(t['name']) + '</A>\n' for t in added_links if t['url'] not in html)
                (pending / original.name).write_text(html[:at]+nodes+html[at:], encoding='utf-8')
    (pending / 'Start Here.html').write_text(tool_list.page(lock, paths, legacy=True), encoding='utf-8')
    note = (f"Candlestick Creator Toolkit | {lock['recorded_on']}\n\n"
            f"Active release: {release}\n"
            f"{len(public['tools'])} Windows tools and {len(public['resources'])} other resources.\n"
            f"{len(packages)} Windows packages. See packages.json in that release for checksums.\n"
            "Open Start Here.html for the tool list, or Launch for application shortcuts.\n"
            "In PowerShell, use .\\toolkit.ps1 list to see the active commands.\n"
            "The active map is evidence/tool-paths.json. Earlier evidence describes previous builds.\n"
            "Restore the files under previous to roll back. See files-added.json for new shortcuts.\n")
    (pending / 'READ ME.txt').write_text(note, encoding='utf-8')


def merge_links(fresh, links, lock):
    known = {t['id'] for t in tool_list.directory()['resources'] if t['access'] == 'separate'}
    protected = {k for r in lock['packages'] for k in r['commands']}
    for key, entry in links.items():
        path = Path(entry['path'])
        if (key not in known or key in protected or not path.is_absolute() or
                not path.is_file() or path.suffix.lower() != '.exe'):
            raise ValueError(f'Invalid application link for {key}')
        fresh[key] = str(path)



def activate(root, release, lock, links=None):
    old = read(root / 'evidence/tool-paths.json')
    fresh = read(release.parent.parent / 'evidence/tool-paths.json')
    fresh.update({k: v for k, v in old.items() if k not in fresh})
    # Keep direct access to pre-existing installations and their user profiles.
    for key in ('obs', 'blender', 'rife'):
        if key in old and key in fresh and not Path(old[key]).is_relative_to(root):
            fresh.setdefault(key + '-system', old[key])
    merge_links(fresh, links or {}, lock)
    previous, pending = release / 'previous', release / 'pending'
    previous.mkdir()
    (pending / 'evidence').mkdir(parents=True)
    (pending / 'Launch').mkdir()
    mapping = pending / 'evidence/tool-paths.json'
    write(mapping, fresh)
    catalog_files(root, pending, release, lock, fresh, links)
    launcher = (root / 'toolkit.ps1').read_text(encoding='utf-8-sig')
    if 'tool-paths.json' not in launcher:
        raise ValueError('Unrecognized toolkit.ps1')
    launcher = launcher.replace("Join-Path $toolkitRoot 'apps\\dotnet-core'",
                                "Split-Path -Parent $toolPaths['dotnet']")
    if "$Tool -eq 'tripo'" not in launcher:
        launcher = launcher.replace("    } elseif ($Tool -eq 'ytdlp') {",
            "    } elseif ($Tool -eq 'tripo' -and $toolPaths[$Tool] -like '*.js') {\n"
            "        & $toolPaths['node'] $toolPaths[$Tool] @ToolArguments\n"
            "    } elseif ($Tool -eq 'ytdlp') {")
    if 'ALASS_FFMPEG_PATH' not in launcher:
        launcher = launcher.replace("    if ($Tool -eq 'capframex') {",
            "    if ($Tool -eq 'alass') {\n"
            "        $oldFF, $oldProbe = $env:ALASS_FFMPEG_PATH, $env:ALASS_FFPROBE_PATH\n"
            "        try {\n"
            "            $env:ALASS_FFMPEG_PATH = $toolPaths['ffmpeg']\n"
            "            $env:ALASS_FFPROBE_PATH = $toolPaths['ffprobe']\n"
            "            & $toolPaths[$Tool] @ToolArguments\n"
            "        } finally {\n"
            "            $env:ALASS_FFMPEG_PATH, $env:ALASS_FFPROBE_PATH = $oldFF, $oldProbe\n"
            "        }\n"
            "    } elseif ($Tool -eq 'capframex') {")
    if 'ConvertFrom-Json -AsHashtable' in launcher:
        launcher = launcher.replace('$toolPaths = Get-Content', '$index = Get-Content').replace(
            'ConvertFrom-Json -AsHashtable',
            'ConvertFrom-Json\n$toolPaths = @{}\nforeach ($entry in $index.PSObject.Properties) { $toolPaths[$entry.Name] = $entry.Value }')
    (pending / 'toolkit.ps1').write_text(launcher, encoding='utf-8')
    shortcuts(mapping, pending / 'Launch')
    files = [f for f in pending.rglob('*') if f.is_file() and f != mapping] + [mapping]
    write(release / 'files-added.json', [f.relative_to(pending).as_posix()
                                       for f in files if not (root / f.relative_to(pending)).exists()])
    applied = []
    try:
        for f in files:
            rel = f.relative_to(pending)
            target, backup = root / rel, previous / rel
            target.parent.mkdir(exist_ok=True)
            if target.exists():
                backup.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(target, backup)
            f.replace(target)
            applied.append(rel)
    except BaseException:
        for rel in reversed(applied):
            if (previous / rel).is_file():
                shutil.copy2(previous / rel, root / rel)
            else:
                (root / rel).unlink()
        raise
    print('Updated launcher, catalog and shortcuts. Backup:', previous)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root', type=Path, required=True)
    p.add_argument('--cache', type=Path)
    p.add_argument('--offline', action='store_true')
    p.add_argument('--models', action='store_true')
    p.add_argument('--tripo', action='store_true', help='Include the optional Tripo CLI')
    p.add_argument('--links', type=Path, help='Optional JSON map of locally installed applications')
    a = p.parse_args()
    links = read(a.links) if a.links else {}
    root = a.root.resolve()
    current = read(root / 'evidence/tool-paths.json')
    if not all((root / f).is_file() for f in ('toolkit.ps1', 'catalog.json', 'Start Here.html')):
        p.error('Expected an existing FMHY toolkit. For a new copy use install_windows.py.')
    lock = read(LOCK)
    merge_links({}, links, lock)
    existing = Path(current['ffmpeg']).parents[3] / 'packages.json'
    want_tripo = a.tripo or ('tripo' in current and Path(current['tripo']).is_relative_to(existing.parent))
    same_links = all(str(Path(row['path'])) == current.get(k) for k, row in links.items())
    active = read(root / 'catalog.json')
    if (existing.is_file() and read(existing) == lock and same_links
            and active.get('stats', {}).get('date') == lock['recorded_on']
            and all(str(item.get('version', '')) == str(links[item['slug']].get('version', ''))
                    for item in active.get('existing', []) if item['slug'] in links)
            and all((root / 'Launch' / (r['shortcut']['name'] + '.lnk')).is_file()
                    for r in lock['packages'] if 'shortcut' in r)
            and (not want_tripo or Path(current.get('tripo', '')).is_file())
            and (not a.models or all((existing.parent / 'models' / m['Name']).is_file()
                                     for m in read(REPO / 'catalog/restoration-downloads.json')))
            and all((Path(current.get(next(iter(r['commands'])), '')).parent /
                     'models' / f['filename']).is_file()
                    for r in lock['packages'] if 'model_bundle' in r for f in r['model_bundle']['files'])
            and all(Path(current.get(key, '')).is_file()
                    for r in lock['packages'] for key in r['commands'])):
        print('This release is already active.')
        return
    builds = root / 'releases'
    builds.mkdir(exist_ok=True)
    bundle = Path(tempfile.mkdtemp(prefix='kit-', dir=builds))
    cmd = [sys.executable, REPO / 'scripts/install_windows.py', '--root', bundle, '--stage']
    if a.cache:
        cmd += ['--cache', a.cache.resolve()]
    if a.offline:
        cmd.append('--offline')
    if a.models:
        cmd.append('--models')
    if want_tripo:
        cmd.append('--tripo')
    subprocess.run(cmd, check=True)
    release, = (bundle / 'releases').iterdir()
    activate(root, release, lock, links)


if __name__ == '__main__':
    main()
