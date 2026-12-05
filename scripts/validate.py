#!/usr/bin/env python3
"""Validate catalog metadata, generated views, and local Markdown links."""
import datetime
import hashlib
import json
import re
import sys
import unicodedata
from urllib.parse import unquote, urlsplit

from build_catalog import ROOT, GROUPS, outputs

TAGS = set('planning acquisition memory synthesis multimodal data sft rl distillation inference context evaluation answer search report discovery cross-spectrum safety'.split())
REQUIRED = {'id', 'name', 'title', 'year', 'paper_url', 'code_url', 'group', 'level', 'tags', 'survey_location', 'summary', 'origin', 'link_status', 'verified_on', 'code_verified_on'}


def slug(text):
    text = re.sub(r'[`*_]', '', text).lower()
    return ''.join(c for c in text if c == '-' or c == '_' or c.isspace() or unicodedata.category(c)[0] in 'LN').replace(' ', '-')


def anchors(text):
    result = set(re.findall(r'<a\s+id="([^"]+)"', text))
    seen = {}
    for heading in re.findall(r'^#{1,6}\s+(.+)$', text, re.M):
        s = slug(heading)
        n = seen.get(s, 0)
        result.add(s if n == 0 else f'{s}-{n}')
        seen[s] = n + 1
    return result


def main():
    papers = json.loads((ROOT / 'data/papers.json').read_text())
    errors, ids, urls, titles = [], set(), set(), set()
    for p in papers:
        ident = p.get('id', '<missing id>')
        missing = REQUIRED - p.keys()
        if missing:
            errors.append(f'{ident}: missing fields {sorted(missing)}')
            continue
        if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', ident) or ident in ids:
            errors.append(f'{ident}: invalid or duplicate ID')
        ids.add(ident)
        title = re.sub(r'\W+', '', p['title']).lower()
        if title in titles:
            errors.append(f'{ident}: duplicate title')
        titles.add(title)
        if p['paper_url'] in urls:
            errors.append(f'{ident}: duplicate paper URL')
        urls.add(p['paper_url'])
        for key in ('paper_url', 'code_url'):
            if key == 'code_url' and not p[key]:
                continue
            u = urlsplit(p[key])
            if u.scheme != 'https' or not u.netloc or re.search(r'\s', p[key]):
                errors.append(f'{ident}: invalid {key}')
        for key in ('name', 'title', 'summary'):
            if not isinstance(p[key], str) or not p[key].strip():
                errors.append(f'{ident}: empty {key}')
        if not isinstance(p['year'], int) or not 1900 <= p['year'] <= datetime.date.today().year:
            errors.append(f'{ident}: invalid year')
        if p['group'] not in GROUPS:
            errors.append(f'{ident}: unknown group')
        if not isinstance(p['tags'], list) or not p['tags'] or set(p['tags']) - TAGS:
            errors.append(f'{ident}: invalid tags')
        if len(set(p['tags'])) != len(p['tags']):
            errors.append(f'{ident}: duplicate tags')
        if p['origin'] not in ('survey', 'community-update'):
            errors.append(f'{ident}: invalid origin')
        if p['origin'] == 'survey' and not p['survey_location']:
            errors.append(f'{ident}: survey entry needs a location')
        if p['origin'] == 'community-update' and p['survey_location']:
            errors.append(f'{ident}: community update must not claim a survey location')
        if p['link_status'] not in ('verified', 'unverified'):
            errors.append(f'{ident}: invalid link status')
        if (p['link_status'] == 'verified') != bool(p['verified_on']):
            errors.append(f'{ident}: primary-link status/date mismatch')
        if bool(p['code_url']) != bool(p['code_verified_on']):
            errors.append(f'{ident}: repository link/date mismatch')
        for key in ('verified_on', 'code_verified_on', 'added_on'):
            if p.get(key):
                try:
                    date = datetime.date.fromisoformat(p[key])
                    if date > datetime.date.today():
                        raise ValueError('future date')
                except (ValueError, TypeError):
                    errors.append(f'{ident}: invalid {key}')
        if p.get('year_basis') not in (None, 'preprint-first-posted'):
            errors.append(f'{ident}: unknown year basis')
        if p.get('reading_sections') and (not isinstance(p['reading_sections'], list) or any(not re.fullmatch(r'[1-7](?:\.[1-9])?', s) for s in p['reading_sections'])):
            errors.append(f'{ident}: invalid chapter reading routes')
        if p['group'] in ('capabilities', 'optimization', 'benchmarks', 'surveys') and p['level']:
            errors.append(f'{ident}: component/index entry should not have a standalone level')
        if p['group'] in ('l0', 'l1', 'boundary', 'l2', 'l3', 'l4') and not p['level']:
            errors.append(f'{ident}: system/discovery entry needs a classification or role')

    if errors:
        print('\n'.join(errors), file=sys.stderr)
        raise SystemExit(1)

    guides = json.loads((ROOT / 'data/guides.json').read_text())
    by_id = {p['id']: p for p in papers}
    if set(guides) != {'l0','l1','boundary','l2','l3','l4'}:
        errors.append('Level guides must cover L0–L4 and the prompted boundary group')
    for group, guide in guides.items():
        family_ids = [i for family in guide['families'] for i in family['ids']]
        if len(family_ids) != len(set(family_ids)):
            errors.append(f'{group}: duplicate system in method families')
        if set(family_ids) != {p['id'] for p in papers if p['group']==group}:
            errors.append(f'{group}: method families must include every system in the group exactly once')
        for field in ('related','benchmarks'):
            if len(guide[field]) != len(set(guide[field])):
                errors.append(f'{group}: duplicate {field} reference')
            for ident in guide[field]:
                if ident not in by_id:
                    errors.append(f'{group}: unknown {field} reference {ident}')
                elif field=='benchmarks' and by_id[ident]['group']!='benchmarks':
                    errors.append(f'{group}: {ident} is not a benchmark entry')
    if errors:
        print('\n'.join(errors), file=sys.stderr)
        raise SystemExit(1)

    for path, expected in outputs(papers).items():
        if not path.exists() or path.read_text() != expected:
            errors.append(f'{path.relative_to(ROOT)}: generated file is stale')

    files = list(ROOT.rglob('*.md'))
    for path in files:
        text = path.read_text()
        for target in re.findall(r'\]\(([^\s)]+)(?:\s+"[^"]*")?\)', text):
            target = unquote(target.strip('<>'))
            if urlsplit(target).scheme or target.startswith('//'):
                continue
            rel, _, anchor = target.partition('#')
            # Editorial fragments render within docs/, so their relative links
            # have the same destination as in the generated guide.
            link_base = ROOT / 'docs' if path.parent == ROOT / 'content' else path.parent
            destination = (link_base / rel).resolve() if rel else path
            try:
                destination.relative_to(ROOT)
            except ValueError:
                errors.append(f'{path.name}: local link escapes repository: {target}')
                continue
            if not destination.exists():
                errors.append(f'{path.name}: missing local target {target}')
            elif anchor and destination.suffix == '.md' and anchor not in anchors(destination.read_text()):
                errors.append(f'{path.name}: missing anchor {target}')

    readme = (ROOT / 'README.md').read_text()
    displayed_figures = re.findall(r'!\[[^\]]*\]\((assets/[^)]+)\)', readme)
    if displayed_figures != ['assets/paper/fig01-spectrum.png']:
        errors.append('Homepage must display only Figure 1 as its main artwork')
    manifest_path = ROOT/'assets/paper/manifest.json'
    if manifest_path.exists():
        manifest=json.loads(manifest_path.read_text())
        if [p['figure'] for p in manifest] != [1,2,3,4,5]:
            errors.append('Figure manifest must contain Figures 1–5 in order')
        for p in manifest:
            pdf=manifest_path.parent/p['pdf']
            preview=manifest_path.parent/p['preview']
            if not pdf.exists() or hashlib.sha256(pdf.read_bytes()).hexdigest()!=p['sha256']:
                errors.append(f"Figure {p['figure']}: source PDF missing or checksum mismatch")
            if not preview.exists() or preview.read_bytes()[:8]!=b'\x89PNG\r\n\x1a\n':
                errors.append(f"Figure {p['figure']}: PNG preview missing or invalid")
    citation = re.search(r'```bibtex\n(.*?)\n```', readme, re.S)
    if not citation or citation[1].strip() != (ROOT / 'citation.bib').read_text().strip():
        errors.append('README citation and citation.bib differ')
    if errors:
        print('\n'.join(errors), file=sys.stderr)
        raise SystemExit(1)
    print(f'PASS: {len(papers)} entries, generated indexes, citation consistency, and links in {len(files)} Markdown files.')


if __name__ == '__main__':
    main()
