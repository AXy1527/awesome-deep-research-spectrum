#!/usr/bin/env python3
"""Optional public HTTP accessibility check; does not modify verification dates."""
import argparse
import concurrent.futures
import datetime
import json
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def check(url):
    try:
        request = urllib.request.Request(url, headers={'User-Agent': 'DeepResearchSpectrum-LinkCheck/1.0'})
        with urllib.request.urlopen(request, timeout=25) as response:
            response.read(1024)
            return {'url': url, 'status': response.status, 'resolved_url': response.url}
    except urllib.error.HTTPError as error:
        return {'url': url, 'status': error.code, 'error': str(error)}
    except (urllib.error.URLError, TimeoutError, OSError) as error:
        return {'url': url, 'status': None, 'error': str(error)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', default='link-report.json')
    args = parser.parse_args()
    papers = json.loads((ROOT / 'data/papers.json').read_text())
    urls = sorted({p[key] for p in papers for key in ('paper_url', 'code_url') if p[key]})
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        results = list(pool.map(check, urls))
    report = {'checked_at': datetime.datetime.now(datetime.timezone.utc).isoformat(), 'results': results}
    Path(args.output).write_text(json.dumps(report, indent=2) + '\n')
    failures = [r for r in results if not r['status'] or r['status'] >= 400]
    for item in failures:
        print(item['url'], item.get('status'), item.get('error', ''))
    print(f'{len(results) - len(failures)}/{len(results)} URLs accessible. Report: {args.output}')
    if failures:
        print('Inspect failures manually: a blocked or rate-limited request is not proof that a link is dead.')
        raise SystemExit(1)


if __name__ == '__main__':
    main()
