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
        params={'user': scholar_id, 'hl': 'en', 'pagesize': 100},
        headers={'User-Agent': 'Mozilla/5.0'},
        timeout=30,
    )
    response.raise_for_status()
    page = BeautifulSoup(response.text, 'html.parser')
    name = page.select_one('#gsc_prf_in')
    citation_cell = page.select_one('#gsc_rsb_st tbody tr td.gsc_rsb_std')
    if name is None or citation_cell is None:
        raise RuntimeError('Google Scholar profile or citation count unavailable')
    count = int(citation_cell.get_text(strip=True).replace(',', ''))
    if count < 0:
        raise RuntimeError('Invalid citation count')

    publications = {}
    for row in page.select('#gsc_a_b .gsc_a_tr'):
        title = row.select_one('.gsc_a_at')
        citations = row.select_one('.gsc_a_ac')
        if title is None or citations is None:
            continue
        paper_ids = parse_qs(urlparse(title['href']).query).get('citation_for_view', [])
        if paper_ids:
            publications[paper_ids[0]] = {
                'num_citations': int(citations.get_text(strip=True).replace(',', '') or '0')
            }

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
