import json
import os
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import parse_qs, urlparse

import requests
from bs4 import BeautifulSoup


def fetch_profile(scholar_id):
    response = requests.get(
        'https://scholar.google.com/citations',
        params={'user': scholar_id, 'hl': 'en'},
        headers={'User-Agent': 'Mozilla/5.0'},
        timeout=30,
    )
    response.raise_for_status()
    page = BeautifulSoup(response.text, 'html.parser')
    name = page.select_one('#gsc_prf_in')
    if name is None or name.get_text(strip=True) != 'Yunzhe Xu':
        raise RuntimeError('Expected Google Scholar profile unavailable')
    count = None
    for row in page.select('#gsc_rsb_st tr'):
        cells = row.find_all('td')
        if len(cells) >= 2 and cells[0].get_text(strip=True) in ('Citations', 'Cited by'):
            count = int(cells[1].get_text(strip=True).replace(',', ''))
            break
    if count is None:
        raise RuntimeError('Google Scholar citation count unavailable')
    if count < 0:
        raise RuntimeError('Invalid citation count')

    publications = {}
    for row in page.select('#gsc_a_b .gsc_a_tr'):
        title = row.select_one('.gsc_a_at')
        citations = row.select_one('.gsc_a_ac')
        if title is None or citations is None:
            continue
        paper_ids = parse_qs(urlparse(title['href']).query).get('citation_for_view', [])
        value = citations.get_text(strip=True).replace(',', '').rstrip('*') or '0'
        if paper_ids and value.isdigit():
            publications[paper_ids[0]] = {'num_citations': int(value)}

    return {
        'name': name.get_text(strip=True),
        'citedby': count,
        'updated': datetime.now(timezone.utc).isoformat(),
        'publications': publications,
    }


if __name__ == '__main__':
    author = fetch_profile(os.environ['GOOGLE_SCHOLAR_ID'])
    output = Path('results')
    output.mkdir(exist_ok=True)
    (output / 'gs_data.json').write_text(json.dumps(author, ensure_ascii=False), encoding='utf-8')
    badge = {'schemaVersion': 1, 'label': 'citations', 'message': str(author['citedby'])}
    (output / 'gs_data_shieldsio.json').write_text(json.dumps(badge), encoding='utf-8')
    print(f"{author['name']}: {author['citedby']} citations")
