#!/usr/bin/env python3
"""Worklist for the periodic store-count refresh (a Chrome-thread job).

    python3 tools/store_refresh_worklist.py <out_dir>

One row per brand with US stores of its own, from the men's map (data/brands) and the women's-only set
(data/brands_womens). Priority: A = 20+ stores (chains open and close most often), B = 5-19, C = 1-4.
Oldest last read first inside a priority. Run at the start of each refresh and brief the pack from <out_dir>.
"""
import csv, glob, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main(out):
    rows, seen = [], set()
    for src, pat in (('men', 'data/brands/*.json'), ('womens', 'data/brands_womens/*.json')):
        for f in glob.glob(os.path.join(ROOT, pat)):
            d = json.load(open(f))
            dr = d.get('doors')
            if not isinstance(dr, dict) or not (dr.get('n') or 0) or d['name'] in seen:
                continue
            seen.add(d['name'])
            n = dr['n']
            ds = re.findall(r'20\d\d-\d\d-\d\d', dr.get('basis', '') or '')
            last = max(ds) if ds else 'unknown'
            rows.append({'priority': 'A' if n >= 20 else 'B' if n >= 5 else 'C', 'brand': d['name'], 'set': src,
                         'site_domain': (d.get('site') or {}).get('domain', ''), 'locator_url': dr.get('locator') or dr.get('locator_url') or '',
                         'our_own_stores': n, 'our_outlets': dr.get('out', 0), 'our_concessions': dr.get('con', 0), 'last_read': last,
                         'our_basis': dr.get('basis', '')})
    rows.sort(key=lambda r: (r['priority'], r['last_read'], -r['our_own_stores'], r['brand'].lower()))
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, 'worklist_brands.csv'), 'w', newline='', encoding='utf-8') as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    with open(os.path.join(out, 'canonical_keys.txt'), 'w', encoding='utf-8') as fh:
        fh.write('\n'.join(sorted(seen, key=str.lower)) + '\n')
    c = {p: sum(1 for r in rows if r['priority'] == p) for p in 'ABC'}
    print(len(rows), 'brands', c, sum(r['our_own_stores'] for r in rows), 'stores')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'refresh_worklist')
