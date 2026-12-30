#!/usr/bin/env python3
"""Build the women's Spectrum — a locations-first map with price bands and no dials.

    python3 tools/womens_records.py      first: writes data/brands_womens/*.json (the men's record shape)
    python3 tools/build_womens.py        writes dist/womens_spectrum.html

One record shape, two folders: data/brands_womens/ (women's-only brands) and data/brands/ (the men's map, read for
the crossovers — men's-map brands in the women's universe). Stores: registers/own_doors_womens_2026-10-10.csv for
the women's records, data/places.json for the men's.
"""
import csv, json, os, re, sys, glob, collections, unicodedata, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NE = ['MA', 'CT', 'ME', 'NH', 'NJ', 'NY', 'PA', 'RI', 'VT', 'DE']
BAND = {'basic': 'Basic', 'premium': 'Premium', 'accessible': 'Accessible', 'trueLux': 'True Luxury', 'pending': 'Pending'}
MENS_GARMENTS = ['T-shirt', 'Polo', 'Dress shirt', 'Jeans', 'Dress pants', 'Sweater', 'Outerwear', 'Shoes']
CH = {'O': 'its own stores', 'D': 'department stores', 'I': 'independent shops', 'W': 'its own site'}


def num(v):
    try:
        return int(float(v))
    except Exception:
        return None


def k(s):
    return re.sub(r'[^a-z0-9]', '', unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower())


def load_ws_tenants():
    """Retail tenants of WS Development's centers (ws_centers_2026-10-22 returns, same rules as the WS venn page):
    {folded name: [centers]}; coming-soon tenants carry a suffix."""
    import build_ws_venn as V
    rows = []
    for f in sorted(glob.glob(os.path.join(ROOT, 'jobs/returns/ws_centers_2026-10-22/return_tenants*.csv'))):
        rows += list(csv.DictReader(open(f, encoding='utf8')))
    drops = {V.fold(r['tenant']) for r in csv.DictReader(open(os.path.join(ROOT, 'registers/ws_tenant_drops_2026-10-22.csv'), encoding='utf8'))}
    M = {}
    for t in rows:
        c = t['category_on_site'].lower(); n = t['tenant_name'].strip()
        if not (any(x in c for x in ('fashion', 'specialty', 'beauty', 'home', 'shopping')) or c == 'nd'): continue
        if V.NOT_RETAIL.search(n) or V.fold(n) in drops: continue
        M.setdefault(V.fold(n), set()).add(t['center'] + (' (coming soon)' if t['status'] == 'coming_soon' else ''))
    # Scope (Sebastian, 14 Dec 2026): any WS center where more than 5 retail tenants were read.
    n = collections.Counter(c.split(' (coming soon)')[0] for v in M.values() for c in v)
    keep = {c for c, k in n.items() if k > 5}
    out = {}
    for f, v in M.items():
        v = sorted(c for c in v if c.split(' (coming soon)')[0] in keep)
        if v: out[f] = v
    return out


# Brands taken off the Other brands list by Sebastian. Paravel: its site is gone, reported shut in 2025 (ruled 20 Oct 2026).
DROP_OTHER = {'Paravel', 'Senreve'}  # Senreve: site shows Shopify's 'store unavailable' (ruled 20 Oct)
# Stores left out by ruling: RH Interior Design and RH Estates are not RH stores (Sebastian, 20 Oct 2026).
DROP_STORE = [('RH', r'^RH (Interior Design|Estates)\b')]


# ---- Retail and resale links (links_brandset_2026-10-20). Only links a reader can trust are shown: a matched brand
# page, never one with no listings, and on the seller-tagged sites (Depop, Poshmark, Vinted) never a generic name that
# other labels share. Order is the card's order.
LINK_SITES = ['SSENSE', 'Net-a-Porter', 'Mytheresa', 'Saks Fifth Avenue', 'Nordstrom', 'Shopbop', 'Farfetch',
              'The RealReal', 'Vestiaire Collective', 'Depop', 'Poshmark', 'Vinted']
RESALE_SITES = {'The RealReal', 'Vestiaire Collective', 'Depop', 'Poshmark', 'Vinted'}
SELLER_TAGGED = {'Depop', 'Poshmark', 'Vinted'}
GENERIC = {'On', 'Sea', 'Purple', 'Represent', 'Elan', 'Rowan', 'Jordan', 'Express', 'Soma', 'Camilla', 'Bode',
           'Still Here', 'CO', 'Eton', 'Greyson', 'ARGENT', 'Palace', 'TWP', 'Toccin', 'Frame', 'HATCH Collection', 'Aether Apparel'}
LINK_SKIP = {('Shopbop', 'CO'), ('The RealReal', 'Ami Paris')}  # Ami Paris: alias found, page not opened  # slug not captured before the wall; page never opened
# Vinted brand families trimmed to the main line (Sebastian, 20 Oct 2026). Alternate spellings of one label stay
# (Burberrys; Hugo Boss / Boss / BOSS Hugo Boss); sub-lines go. The count is dropped: it was read on the whole family.
VINTED_MAIN = {'Burberry': ['364', '1755472'], 'Barbour': ['46805'], 'BOSS': ['120', '25383', '6039857'],
               "Levi's": ['10'], 'Lacoste': ['304'], 'Moncler': ['6539']}


def load_links():
    out = collections.defaultdict(dict)
    files = sorted(glob.glob(os.path.join(ROOT, 'jobs/returns/links_brandset_2026-10-20/partB/return_*.csv'))) + \
        sorted(glob.glob(os.path.join(ROOT, 'jobs/returns/links_brandset_2026-10-20/partA/*/return.csv'))) + \
        sorted(glob.glob(os.path.join(ROOT, 'jobs/returns/links_brandset_2026-10-20/trr/return.csv')))  # TRR rerun, 20 Oct
    for f in files:
        for r in csv.DictReader(open(f, encoding='utf8')):
            site = r['site'].strip(); n = r['brand']
            site = {'Saks': 'Saks Fifth Avenue', 'NAP': 'Net-a-Porter', 'Vestiaire': 'Vestiaire Collective'}.get(site, site)
            if r['match'].strip() not in ('exact', 'alias') or not r['url'].startswith('http'): continue
            if (site, n) in LINK_SKIP: out[n].pop(site, None); continue
            if site == 'Farfetch' and 'redirects to the sale' in r['note']: continue  # the link lands on a sale page
            if site not in SELLER_TAGGED and n == 'Elan': continue  # category not checked; another Elan sells swim
            if site == 'Net-a-Porter': r['listings'] = 'ND'  # counts overlapped between pages before the wall (NOTE)
            if site in SELLER_TAGGED and n in GENERIC: continue
            ls = (r.get('listings') or '').strip()
            if ls in ('0',): continue
            u = r['url']
            if site == 'Vinted' and n in VINTED_MAIN:
                u = 'https://www.vinted.com/catalog?catalog[]=1904' + ''.join('&brand_ids[]=' + i for i in VINTED_MAIN[n]); ls = ''
            mens = bool(re.search(r'/men$|-Men$|catalog\[\]=5(&|$)', u))  # a men's page where the brand has no women's one
            out[n][site] = [u, ls if ls and ls not in ('ND', 'NC', 'NONE') else ''] + ([1] if mens else [])
    return {n: [[s] + d[s] for s in LINK_SITES if s in d] for n, d in out.items()}


# ---- Instagram and TikTok (social_2026-10-20): handle and followers as the profile showed them, read 20 Oct 2026.
SOCIAL_EXTRA = {'Ruti': {'ig': ['ruti', '104K', 104000], 'tt': ['shopruti', '2.4K', 2426]},  # read in add_ruti_2026-10-20
                'Madewell': {'ig': ['madewell', '1.6M', 1600000], 'tt': ['madewell', '75.1K', 75100]},  # read in add_madewell_ae_uo_choo_2026-10-22
                'American Eagle': {'ig': ['americaneagle', '3.8M', 3800000], 'tt': ['americaneagle', '785.7K', 785700]},
                'Urban Outfitters': {'ig': ['urbanoutfitters', '8.5M', 8500000], 'tt': ['urbanoutfitters', '450.5K', 450500]},
                'Jimmy Choo': {'ig': ['jimmychoo', '13.3M', 13300000], 'tt': ['jimmychoo', '699.4K', 699400]}}  # read in add_ruti_2026-10-20
# Unverified TikTok accounts that are probably the brand's, added for Sebastian to check (20 Oct 2026).
for _b, _h, _s, _n in (('White House Black Market', 'whitehouseblackmarket', '4K', 4005), ('Still Here', 'stillherenewyork', '10.1K', 10100),
                       ('Indochino', 'indochino', '1.6K', 1616), ('State & Liberty', 'stateandliberty', '961', 961),
                       ('Veronica Beard', 'veronicabeard', '79.3K', 79300), ('TOTEME', 'toteme', '364', 364), ('Malin+Goetz', 'malinandgoetz', '4.5K', 4494)):
    SOCIAL_EXTRA.setdefault(_b, {})['tt'] = [_h, _s, _n]


def load_social():
    out = collections.defaultdict(dict)
    f = os.path.join(ROOT, 'jobs/returns/social_2026-10-20/return_all.csv')
    if os.path.exists(f):
        for r in csv.DictReader(open(f, encoding='utf8')):
            if r['status'] not in ('done', 'handle_only') or not r['handle'] or r['handle'] in ('NONE', 'NC'): continue
            try: n = int(float(r['followers']))
            except ValueError: n = None
            out[r['brand']][{'instagram': 'ig', 'tiktok': 'tt'}[r['platform']]] = [r['handle'], r['followers_shown'] if n is not None else '', n]
    for b, d in SOCIAL_EXTRA.items(): out[b].update(d)
    return out


CARD_SHARED = ['const esc=', 'const fmtDate=', 'const mapUrl=', 'const ST=', 'const REGION=', 'const REG_OF=', 'const NOT_VENUE=', 'function district(',
               'function storeTree(', 'function aboutHtml(', 'function soRow(', 'const RESALE_SITES=', 'function lkRows(', 'const CATN=']


def js_piece(src, start):
    """One top-level statement from the Explorer's script, from its first line to where its brackets close."""
    i = src.find('\n' + start)
    if i < 0: raise SystemExit(f'cards: {start} not found in the template')
    i += 1; d = 0; j = i
    while j < len(src):
        ch = src[j]
        if ch in '{([': d += 1
        elif ch in '})]': d -= 1
        elif ch == '\n' and d == 0: break
        j += 1
    return src[i:j]


def write_cards(data, tpl):
    """Brand cards for the companion pages: app/sub/cards.js (code, with the Explorer's own pieces copied in) and
    app/sub/cards_data.js (the brand data, loaded on the first click). Social handles for brands off the Explorer too."""
    sys.path.insert(0, os.path.join(ROOT, 'tools'))
    from build_ws_venn import ALIAS, fold
    code = open(os.path.join(ROOT, 'app/sub/cards.tpl.js'), encoding='utf8').read()
    code = code.replace('/*__SHARED__*/', '\n'.join(js_piece(tpl, s) for s in CARD_SHARED))
    open(os.path.join(ROOT, 'app/sub/cards.js'), 'w', encoding='utf8').write(code)
    soc = {fold(n): d for n, d in load_social().items()}
    cx = {'built': data['built'], 'ne': data['ne'], 'alias': ALIAS, 'soc': soc,
          'brands': data['brands'], 'other': data['other']}
    open(os.path.join(ROOT, 'app/sub/cards_data.js'), 'w', encoding='utf8').write('window.CX_DATA=' + json.dumps(cx, ensure_ascii=False, separators=(',', ':')) + ';')


def write_maggie(data):
    """Maggie's List (app/sub/maggies-list.html): the brands Maggie picked from an Explorer export (22 Oct 2026),
    shown with the Explorer's current tiers and store counts. Tier as the Explorer shows it at its default cuts."""
    TN = {'Basic': 'Tier 1', 'Premium': 'Tier 2', 'Accessible': 'Tier 3', 'True Luxury': 'Tier 4'}
    def shown(b):
        m = b.get('m')
        return b['band'] if m is None else ('Premium' if m < 200 else 'Accessible' if m <= 600 else 'True Luxury')
    B = {b['n']: b for b in data['brands']}; O = {o['n']: o for o in data['other']}
    CATN = {'jewelry_high': 'High jewelry and watches', 'jewelry_fine': 'Fine and demi-fine jewelry', 'bags': 'Bags and leather goods', 'eyewear': 'Eyewear',
            'travel': 'Travel', 'home': 'Home', 'beauty_retailer': 'Beauty stores', 'fragrance': 'Fragrance', 'skin_body': 'Skin and body', 'makeup': 'Makeup'}
    L, missing = [], []
    for r in csv.DictReader(open(os.path.join(ROOT, 'registers/maggies_list_2026-10-22.csv'), encoding='utf8')):
        n = r['brand']
        if n in B:
            b = B[n]; t = TN.get(shown(b), shown(b))
            L.append({'n': n, 't': t, 's': b['own'], 'seg': b.get('sg') or '', 'was': r['tier_at_export'] if t != r['tier_at_export'] else ''})
        elif n in O:
            o = O[n]; L.append({'n': n, 't': '', 'cat': CATN.get(o['cat'], o['cat']), 's': o['own']})
        else:
            missing.append(n)
    L.sort(key=lambda x: (x.get('cat') or '', x['n'].lower()))
    tpl = open(os.path.join(ROOT, 'app/sub/maggies-list.tpl.html'), encoding='utf8').read()
    html = tpl.replace('/*DATA*/', 'var L=' + json.dumps(L, ensure_ascii=False) + ';var MISSING=' + json.dumps(missing, ensure_ascii=False) + ';var PICKED="22 October 2026";')
    open(os.path.join(ROOT, 'app/sub/maggies-list.html'), 'w', encoding='utf8').write(html)


def write_spatial(data):
    """Spatial list (app/sub/spatial-list.html, 22 Dec 2026): a page like Maggie's List for the brands Sebastian was given from Spatial.
    Built from Maggie's template with the names swapped; brands not on the Explorer are listed in the footer."""
    TN = {'Basic': 'Tier 1', 'Premium': 'Tier 2', 'Accessible': 'Tier 3', 'True Luxury': 'Tier 4'}
    def shown(b):
        m = b.get('m')
        return b['band'] if m is None else ('Premium' if m < 200 else 'Accessible' if m <= 600 else 'True Luxury')
    B = {b['n']: b for b in data['brands']}; O = {o['n']: o for o in data['other']}
    CATN = {'jewelry_high': 'High jewelry and watches', 'jewelry_fine': 'Fine and demi-fine jewelry', 'bags': 'Bags and leather goods', 'eyewear': 'Eyewear',
            'travel': 'Travel', 'home': 'Home', 'beauty_retailer': 'Beauty stores', 'fragrance': 'Fragrance', 'skin_body': 'Skin and body', 'makeup': 'Makeup'}
    L, missing = [], []
    for r in csv.DictReader(open(os.path.join(ROOT, 'registers/spatial_list_2026-12-22.csv'), encoding='utf8')):
        n = r['brand']
        if n in B:
            b = B[n]; L.append({'n': n, 't': TN.get(shown(b), shown(b)), 's': b['own'], 'seg': b.get('sg') or ''})
        elif n in O:
            o = O[n]; L.append({'n': n, 't': '', 'cat': CATN.get(o['cat'], o['cat']), 's': o['own']})
        else:
            missing.append(n)
    L.sort(key=lambda x: (x.get('cat') or '', x['n'].lower()))
    h = open(os.path.join(ROOT, 'app/sub/maggies-list.tpl.html'), encoding='utf8').read()
    def sw(a, b):
        nonlocal h
        assert a in h, a[:60]; h = h.replace(a, b)
    sw('<title>Maggie’s List</title>', '<title>Spatial list</title>')
    sw('<h1>Maggie’s List</h1>', '<h1>Spatial list</h1>')
    sw('The brands Maggie picked from The Cyprus Brand Explorer, by tier.', 'The brands on the Spatial list, from The Cyprus Brand Explorer, by tier.')
    sw('>Maggie’s list</span>', '>Spatial list</span><a href="maggies-list.html" style="display:inline-block;padding:6px 14px;border-radius:999px;border:1px solid #1C7C74;text-decoration:none;font-weight:500;color:#1C7C74;background:#fff">Maggie’s list →</a>')
    sw("a.download='maggies_list.csv'", "a.download='spatial_list.csv'")
    sw('lists:["Maggie’s list"]', 'lists:["Spatial list"]')
    sw("var rows=[['Tier','Brand','US stores','Segment or category','Tier when picked']]", "var rows=[['Tier','Brand','US stores','Segment or category']]")
    sw("x.seg||x.cat||'',x.was||'']}));", "x.seg||x.cat||'']}));")
    sw("""$('foot').textContent='Picked '+PICKED+'. Tiers and store counts are the Explorer’s current figures; “was” marks a brand whose tier has changed since.'+(MISSING.length?' No longer on the Explorer: '+MISSING.join(', ')+'.':'');""",
       """$('foot').textContent='Listed '+PICKED+'. Tiers and store counts are the Explorer’s current figures.'+(MISSING.length?' Not on the Explorer: '+MISSING.join(', ')+'.':'');""")
    html = h.replace('/*DATA*/', 'var L=' + json.dumps(L, ensure_ascii=False) + ';var MISSING=' + json.dumps(missing, ensure_ascii=False) + ';var PICKED="22 December 2026";')
    open(os.path.join(ROOT, 'app/sub/spatial-list.html'), 'w', encoding='utf8').write(html)


def tier(n):
    if n is None: return 'NC'
    if n == 0: return 'none'
    if n <= 4: return 'flagship'
    if n <= 19: return 'circuit'
    if n <= 50: return 'network'
    if n <= 250: return 'chain'
    return 'mass'


def clean(x, extra=()):
    return '' if (x or '').lower() in ('nc', 'none', '', 'street', 'not stated', 'street / unknown') + tuple(extra) else x


def about_of(b):
    """The About block from a record in the men's shape (either folder)."""
    o = b.get('ownership') or {}; s = b.get('season') or {}; q = b.get('quote'); r = b.get('resale') or {}; c = b.get('certs') or {}; one = b.get('onething') or {}
    origin = b.get('origin', '')
    if origin.startswith('Founding date') or origin == 'Not yet read.':
        origin = ''
    quote = q['q'] if q else ''
    who = ', '.join(x for x in ((q or {}).get('who', ''), (q or {}).get('src', '')) if x)
    if not quote and b.get('opview'):
        m = re.match(r'^[“"](.+?)[”"]\s*[—–-]\s*(.*)$', b['opview'].strip(), re.S)
        if m: quote, who = m.group(1), m.group(2)
    a = {'sells': b.get('why', ''), 'chan': [CH[x] for x in b.get('chan', []) if x in CH], 'founded': origin,
         'owner': o.get('owner', ''), 'ownerurl': o.get('u', ''), 'sig': one.get('p', ''), 'sigurl': one.get('u', ''), 'pron': '' if (b.get('say') or '').strip() in ('ND', 'NC', 'NONE') else b.get('say', ''),
         'quote': quote, 'who': who, 'qurl': (q or {}).get('u', ''),
         'look': s.get('l', '') if s.get('u') else '', 'lookurl': s.get('u', ''),
         'vinted': (r.get('vinted') or {}).get('u', ''), 'trr': (r.get('therealreal') or {}).get('u', ''), 'grailed': (r.get('grailed') or {}).get('u', ''),
         'bcorp': (c.get('bcorp') or {}).get('e', ''), 'gots': (c.get('gots') or {}).get('e', ''),
         'status': (b.get('facts_read') or {}).get('status', 'read')}
    return a if any(a[x] for x in ('sells', 'founded', 'owner', 'sig', 'quote')) else None


def natural_of(b):
    """Natural-fibre band, the men's cuts (99.95 / 95 / 85 / 70) on the share of styles led by a natural fibre; None where unread or held."""
    f = b.get('fibre')
    if not f or not f.get('t') or not b.get('fabric'):
        return None
    if 'n_pct' in f:
        if not f.get('w') or f['w'] < 20: return None
        share = f['n_pct']
    else:
        disc = f.get('n', 0) + f.get('s', 0) + f.get('c', 0)
        if not disc or f.get('w') is None or f['w'] / f['t'] < 0.5: return None
        share = 100 * f['n'] / disc
    return 5 if share >= 99.95 else 4 if share >= 95 else 3 if share >= 85 else 2 if share >= 70 else 1


CF = {}
_cff = os.path.join(ROOT, 'registers/clean_fibre.csv')
if os.path.exists(_cff):
    CF = {r['brand']: r for r in csv.DictReader(open(_cff, encoding='utf8'))}


def clean_of(b):
    """Natural-or-lyocell band on the share of judged styles whose every fibre is natural or lyocell (elastane ≤ 5%); men's cuts."""
    if not b.get('fabric'):
        return None
    f = b.get('fibre') or {}
    share, n = f.get('clean_pct'), f.get('clean_n')
    if share is None:
        r = CF.get(b['name'])
        if r and num(r['styles_judged']) and num(r['styles_judged']) >= 20:
            share, n = num(r['clean_pct']), num(r['styles_judged'])
    if share is None:
        return None
    return 5 if share >= 99.95 else 4 if share >= 95 else 3 if share >= 85 else 2 if share >= 70 else 1


def fibre_line(b):
    f = b.get('fibre')
    if not f or not f.get('t'):
        return ''
    if 'n_pct' in f:  # women's record: percentages of a sample
        cel = f"{f['c_pct']}% cellulosic" + (f" (lyocell {f['ly_pct']}%, viscose and other {f['cv_pct']}%)" if f.get('ly_pct') is not None and f['c_pct'] else '')
        return f"{f['t']} styles on the site; of {f['w']} read with a composition, {f['n_pct']}% natural-led, {f['s_pct']}% synthetic, {cel}; {f['spandex']} with elastane; {'one cloth story' if f['sp']=='one' else 'two cloth stories' if f['sp']=='split' else f['sp']}."
    disc = f.get('n', 0) + f.get('s', 0) + f.get('c', 0)
    if not disc:
        return ''
    return f"{f['t']} men's styles counted; of {f['w']} stating a composition, {round(100*f['n']/disc)}% natural-led, {round(100*f['s']/disc)}% synthetic, {round(100*f.get('c',0)/disc)}% cellulosic."


def prices_of(b):
    pr = b.get('prices')
    if not pr: return None
    out = {}
    for g, p in zip(b.get('garments') or MENS_GARMENTS, pr):
        out[g.lower()] = p if isinstance(p, list) else ('NONE' if p is None else p)
    return out



# ---- reader-facing wording (copy review, 16 Oct 2026): the panel shows evidence, not how we worked ----
FIB = {'cotton': 'cotton', 'cashmere': 'cashmere', 'linen': 'linen', 'silk': 'silk', 'a synthetic': 'synthetic',
       'wool (alpaca, mohair and camel counted with it)': 'wool (alpaca, mohair and camel included)', 'wool': 'wool'}


def tidy_note(v):
    v = (v or '').strip()
    if not v or 'NC; share of range NC' in v or re.match(r'(?i)^(NC\b|seeded|authored|\[authored|rescored|no fabric dials|shoe house;|sells a tee as a basic|a named tee in the range)', v):
        return ''
    v = re.sub(r'\s*—\s*seeded .*$', '', v)
    m = re.match(r'^(\d+)% of (?:\d+ )?(?:the )?sampled styles with a composition are (?:led by (.+?)|in denim \(the jeans category or denim cloth\));', v)
    if m:
        pct, f = m.group(1), m.group(2)
        what = 'denim' if f is None else 'mostly ' + FIB.get(f, f)
        return f'None of the styles checked are {what}.' if pct == '0' else f'{pct}% of styles checked are {what}.'
    v = re.sub(r'^Thread proposed \d \([^)]*\):\s*', '', v)
    v = re.sub(r'\s*Seated as proposed, pending ruling\.?\s*$', '', v)
    if re.match(r'^(\[\]\s*)?—\s*NONE; share of range 0%?\.?$', v.strip()) or v.strip().startswith('— NONE'):
        return 'No named performance fabric.'
    v = re.sub(r'^no named technical fabric on the site\.?$', 'No named performance fabric.', v)
    v = re.sub(r'^named fabrics NONE\b\s*', 'No named performance fabric ', v)
    v = re.sub(r'^named fabrics\s+', 'Named fabrics: ', v)
    v = re.sub(r'^\[(.*?)\]\s*—\s*owned; share of range (\d+)%\.?$', lambda m: 'Its own fabrics (' + ', '.join(x.strip().strip('"') for x in m.group(1).split(',')) + f') on {m.group(2)}% of the range.', v)
    v = v.replace(' — ', ': ').replace('—', ', ')
    v = re.sub(r'\bfibre', 'fiber', v)
    # Scoring talk is ours, not the reader's. Drop the clauses and sentences that argue the number.
    v = re.sub(r'\s*\[[^\]]*\]', '', v)
    v = re.sub(r",? so (?:it(?:'|’)s|this is|it sits at) (?:a )?\d\b", '', v)
    SCORE = re.compile(r"(?i)\bis a \d\b|\b(?:a|an) \d\b|^\d\b|\b\d (?:on|if|until)\b|pending|\bruled\b|held at|proposed|rubric|\brule\b|not read|read rendered|\bscor|lifts it|would need")
    sents = [x for x in re.split(r'(?<=[.!?])\s+', v) if x and not SCORE.search(x)]
    return ' '.join(sents).strip()


def tidy_basis(v):
    v = (v or '').strip(); hand = 'hand-' in v
    v = re.sub(r'\s*\((?:women.s price pass|the men.s map)[^)]*\)', '', v)
    m = re.match(r'^men.s dress-shirt and sweater entry, mean \$(\d+)', v)
    if m: return f'Men’s shirt and sweater start at ${m.group(1)} on average.'
    m = re.match(r'^mean of blouse and sweater entry \$(\d+)', v)
    if m: return f'Blouse and sweater start at ${m.group(1)} on average.' + (' Placed by hand.' if hand else '')
    m = re.match(r'^mean of blouse entry \$(\d+)', v)
    if m: return f'Blouse starts at ${m.group(1)}; no sweater priced.' + (' Placed by hand.' if hand else '')
    m = re.match(r'^mean of sweater entry \$(\d+)', v)
    if m: return f'Sweater starts at ${m.group(1)}; no blouse priced.' + (' Placed by hand.' if hand else '')
    m = re.match(r'^core tee \$([\d.]+) and core blouse \$([\d.]+)', v)
    if m: return f'Basic tee {money(m.group(1))}, blouse {money(m.group(2))}.'
    m = re.match(r'^core tee \$([\d.]+) with no woven blouse', v)
    if m: return f'Basic tee {money(m.group(1))}; no blouse priced.'
    m = re.match(r'^shoe house, banded on shoe entry \$(\d+)', v)
    if m: return f'Shoes start at ${m.group(1)}.'
    if v.startswith('banded on its men'): return 'Placed on its men’s prices.'
    v = re.sub(r'(?i)\s*\((?:thread proposal|thread re-read)\)', '', v)
    v = re.sub(r'(?i)^(?:provisional, )?for ruling(?:, \d+ Oct)?:\s*|^ruled \d+ Oct:\s*|^core-garment rule, \d+ Oct:\s*|^everyday selling price is the price, \d+ Oct:\s*', '', v)
    v = re.sub(r'(?i)^price read blocked \(complete\);\s*', '', v)
    v = re.sub(r'(?i)^no priced staple;\s*', 'No staple garment priced. ', v)
    v = re.sub(r'(?i);?\s*hand-band\w*', '. Placed by hand', v)
    v = re.sub(r'(?i)Exact figures are whole dollars\.\s*', '', v)
    v = re.sub(r'\bseated on\b', 'placed on', v)
    v = v.replace(' — ', ': ').strip()
    return (v[:1].upper() + v[1:]).rstrip('.') + '.' if v else v


# One-off placements, worded by hand so the method reads first (23 Oct 2026)
BASIS_HAND = {
    'Cozy Earth': 'No blouse or sweater priced. Placed by hand on its dress, trouser and outerwear prices, which start at $127 on average; it is mainly a bedding and loungewear brand.',
    'Miguelina': 'Blouse starts at $423; no sweater priced. Placed on its tops from $215 and dresses from $495, not the blouse alone.',
    'Suzie Kondi': 'Placed on its $325 shirt and $295 track pants. Its only sweater is a $2,295 made-to-order hand-knit, not a staple.',
}


def money(x):
    x = float(x); return f'${x:,.0f}' if x == int(x) else f'${x:,.2f}'


def xbasis(prices, bandv, m):
    """One wording per method, the same as the women's-only brands (23 Oct 2026)."""
    lo = lambda g: prices[g][0] if isinstance(prices.get(g), list) else None
    t, bl, sw = lo('t-shirt') if lo('t-shirt') is not None else lo('tee'), lo('blouse'), lo('sweater')
    if bandv == 'Basic':
        if t is not None and bl is not None: return f'Basic tee {money(t)}, blouse {money(bl)}.'
        if t is not None: return f'Basic tee {money(t)}; no blouse priced.'
        return 'Placed on its women’s range.'
    if bl is not None and sw is not None: return f'Blouse and sweater start at {money(m)} on average.'
    if bl is not None: return f'Blouse starts at {money(bl)}; no sweater priced.'
    if sw is not None: return f'Sweater starts at {money(sw)}; no blouse priced.'
    return 'No blouse or sweater priced; placed on the rest of its women’s range.'


def tidy_fi(v):
    m = re.search(r'of (\d+) (?:read with a composition|stating a composition), (\d+)% natural-led, (\d+)% synthetic, (\d+)% cellulosic(?: \(lyocell (\d+)%)?', v or '')
    if not m: return (v or '').replace('fibre', 'fiber')
    n, nat, syn, cel, ly = m.groups()
    out = f'Of {n} styles checked, {nat}% are mostly natural fibers, {syn}% synthetic and {cel}% rayon-type fibers'
    return out + (f' ({ly}% lyocell).' if ly and ly != '0' else '.')

def main():
    womens = [json.load(open(f, encoding='utf8')) for f in sorted(glob.glob(os.path.join(ROOT, 'data/brands_womens/*.json')))]
    men = {k(b['name']): b for b in (json.load(open(f, encoding='utf8')) for f in glob.glob(os.path.join(ROOT, 'data/brands/*.json')))}
    universe = {k(r['brand']) for r in csv.DictReader(open(os.path.join(ROOT, 'registers/womens_universe_counted_2026-10-10.csv'), encoding='utf8'))}
    # Crossover Part A (15 Oct 2026): men's-map brands whose own US site sells a women's clothing range join as crossovers.
    # Only `yes` joins; `partial` and `NC` wait for a ruling.
    xa = os.path.join(ROOT, 'jobs/returns/womens_crossover_a_2026-10-15/return_a.csv')
    if os.path.exists(xa):
        universe |= {k(r['brand']) for r in csv.DictReader(open(xa, encoding='utf8')) if r['womens_clothing'].strip() == 'yes'}
    # Follow-up of 15 Oct: re-reads of brands Part A left open. Dover Street Market counts as a Comme des Garçons door
    # (ruled 15 Oct 2026), so CDG's DSM evidence makes it a crossover.
    xf = os.path.join(ROOT, 'jobs/returns/followup_2026-10-15/part1/return_a.csv')
    if os.path.exists(xf):
        universe |= {k(r['brand']) for r in csv.DictReader(open(xf, encoding='utf8')) if r['womens_clothing'].strip() == 'yes'}
    # The Cyprus Brand Set (15 Oct 2026, Sebastian): the men's-map brands read as selling no women's clothing join too,
    # marked men's only. Later answers win (the follow-up re-read Allen Edmonds).
    ans = {}
    for f in (xa, xf):
        if os.path.exists(f):
            ans.update({k(r['brand']): r['womens_clothing'].strip() for r in csv.DictReader(open(f, encoding='utf8'))})
    # Brands added to the men's map with their women's read in the same job (20 Oct 2026: Stio and Roark).
    WXP = {}; WXL = {}; XOFF = []
    for job in ('add_stio_cuts_roark_2026-10-19',):
        xc = os.path.join(ROOT, f'jobs/returns/{job}/part2_womens/return_crossover.csv')
        if os.path.exists(xc):
            for r in csv.DictReader(open(xc, encoding='utf8')):
                ans[k(r['brand'])] = r['womens_clothing'].strip()
                if r['womens_clothing'].strip() == 'yes': universe.add(k(r['brand']))
        xd = os.path.join(ROOT, f'jobs/returns/{job}/part2_womens/return_dials.csv')
        if os.path.exists(xd):
            for r in csv.DictReader(open(xd, encoding='utf8')):
                WXL[k(r['brand'])] = {gn.lower(): r[g + '_listing_url'] for gn, g in zip(['T-shirt', 'Blouse', 'Sweater', 'Jeans', 'Trousers', 'Dress', 'Outerwear', 'Shoes'], ['tee', 'blouse', 'sweater', 'jeans', 'trousers', 'dress', 'outerwear', 'shoes']) if r.get(g + '_listing_url', '').startswith('http')}
        xp = os.path.join(ROOT, f'jobs/returns/{job}/part2_womens/return_prices.csv')
        if os.path.exists(xp):
            for r in csv.DictReader(open(xp, encoding='utf8')):
                WXP[k(r['brand'])] = r
    # Crossover women's price pass (prices_crossovers_2026-10-15, merged 20 Oct 2026): crossovers band on what they
    # charge women. Held rows with no band stay on their men's prices.
    xcp = os.path.join(ROOT, 'jobs/returns/prices_crossovers_2026-10-15/return.csv')
    if os.path.exists(xcp):
        for r in csv.DictReader(open(xcp, encoding='utf8')):
            # Polo Ralph Lauren: only the first 12 tiles per listing could be read, its mean $12 under the line; the thread
            # calls the band unconfirmed, so it stays on its men's prices until the full range is read (20 Oct).
            if r['brand'] in ('Polo Ralph Lauren',): continue
            if r['band_proposed'].strip() in ('Basic', 'Premium', 'Accessible', 'True Luxury') and k(r['brand']) not in WXP:
                WXP[k(r['brand'])] = r
    menonly = {kk for kk, v in ans.items() if v == 'no'}
    universe |= menonly
    doors = collections.defaultdict(list)
    for r in csv.DictReader(open(os.path.join(ROOT, 'registers/own_doors_womens_2026-10-10.csv'), encoding='utf8')):
        if r['format'] == 'own-door' and r['status'] == 'open':
            doors[r['brand']].append({'sn': r['store_name'], 'a': r['street'], 'c': r['city'], 's': r['state'], 'z': clean(r['zip']), 'v': clean(r['venue']), 'op': clean(r['operator'])})
    places = json.load(open(os.path.join(ROOT, 'data/places.json')))
    mstores = collections.defaultdict(list)
    for p in places:
        if p['k'] == 'o':
            mstores[p['n']].append({'sn': p.get('bn', '') or '', 'a': p.get('a', ''), 'c': p['c'], 's': p['s'], 'z': p.get('z', ''), 'v': p.get('v2', ''), 'op': p.get('op', '')})

    brands = []
    for b in womens:
        d = b['doors']; stores = doors.get(b['name'], [])
        brands.append({'n': b['name'], 'band': BAND[b['band']], 'basis': b.get('band_note', ''), 'own': d['n'], 'out': d.get('out', 0), 'con': d.get('con', 0),
                       'tier': tier(d['n']), 'stores': stores, 'ne': sum(1 for s in stores if s['s'] in NE), 'locator': d.get('locator', ''),
                       'read': (d.get('basis') or '').replace('doors_womens ', ''), 'note': d.get('note', ''), 'src': b.get('src', 'womens'),
                       'prices': prices_of(b), 'lh': bool(b.get('leather_high_held')), 'depts': b.get('depts', 0), 'about': about_of(b), 'm': b.get('band_mean'),
                       'f': b.get('focus') or None, 'fa': b.get('fabric') or None, 'gl': {k.lower(): u for k, u in (b.get('garment_links') or {}).items()} or None,
                       'fi': fibre_line(b), 'nt': b.get('notes') or {}, 'nat': natural_of(b), 'cf': clean_of(b), 'cfl': (CF.get(b['name']) or {}).get('clean_with_lyocell')})
    for kk, b in men.items():
        if kk not in universe: continue
        d = b.get('doors', {}); n = d.get('n') if d.get('c') in ('full', 'count', 'partial') else None
        if not n: continue
        stores = mstores.get(b['name'], [])
        pr = b.get('prices') or []
        st = [x[0] for x in (pr[2] if len(pr) > 2 else None, pr[5] if len(pr) > 5 else None) if isinstance(x, list) and len(x) < 3]
        m = round(sum(st) / len(st)) if st and b['band'] in ('premium', 'accessible', 'trueLux') else None
        basis = (f"men’s dress-shirt and sweater entry, mean ${m}, at the women’s cuts" if m is not None else 'banded on its men’s range (the men’s map)' + ((': ' + b['band_note']) if b.get('band_note') else ''))
        note = 'Prices and facts are from the brand’s men’s record until its women’s prices are read.'
        wp = WXP.get(kk); bandv = BAND[b['band']]; prices = prices_of(b); m_men, basis_men = m, basis
        if wp:
            # Women's prices read: band on the women's rule as proposed by the thread, prices from the women's range.
            def cell(g):
                lo, hi = wp.get(g + '_low', ''), wp.get(g + '_high', '')
                if lo in ('NONE', '') or wp.get(g + '_basis') == 'NONE': return 'NONE'
                if lo in ('NC', 'np', 'ND'): return lo
                try: return [int(round(float(lo))), int(round(float(hi if hi not in ('NC', 'np', 'ND', '') else lo)))]
                except ValueError: return 'NC'
            WG = ['tee', 'blouse', 'sweater', 'jeans', 'trousers', 'dress', 'outerwear', 'shoes']
            prices = {g.lower(): cell(w) for g, w in zip(['T-shirt', 'Blouse', 'Sweater', 'Jeans', 'Trousers', 'Dress', 'Outerwear', 'Shoes'], WG)}
            tp = {'Tier 1': 'Basic', 'Tier 2': 'Premium', 'Tier 3': 'Accessible', 'Tier 4': 'True Luxury'}
            bp = wp.get('band_proposed', '').strip()
            mt = re.match(r'Tier [1-4]', bp)
            if mt: bandv = tp[mt.group(0)]
            elif bp in ('Basic', 'Premium', 'Accessible', 'True Luxury'): bandv = bp
            ent = [prices[g][0] for g in ('blouse', 'sweater') if isinstance(prices.get(g), list)]
            m = round(sum(ent) / len(ent)) if ent else None
            mband = None if m is None else ('Premium' if m < 200 else 'Accessible' if m <= 600 else 'True Luxury')
            if mband and bandv != 'Basic' and mband != bandv:
                # The thread proposed a band against its own blouse-and-sweater mean (a weak garment read: Off-White's
                # pajama shirts, CDG's unisex line), pending Sebastian's ruling (20 Oct 2026).
                # Until then the brand stays where its men's prices put it: a weak read does not move it.
                XOFF.append((b['name'], bandv, m)); bandv = BAND[b['band']]; m = m_men
            if bandv == 'Basic':
                m = None  # Basic is the tee-and-blouse test, not a mean; the tier sliders leave it where it is
            weak = bool(XOFF and XOFF[-1][0] == b['name'])
            basis = basis_men if weak else xbasis(prices, bandv, m)
            note = 'Prices are from the brand’s women’s range.'
        gl = WXL.get(kk) if wp else ({k.lower(): u for k, u in (b.get('garment_links') or {}).items()} or None)
        brands.append({'n': b['name'], 'band': bandv, 'm': m, 'basis': basis, 'own': n,
                       'out': d.get('out', 0) or 0, 'con': d.get('con', 0) or 0, 'tier': tier(n), 'stores': stores, 'ne': sum(1 for s in stores if s['s'] in NE),
                       'locator': '', 'read': (d.get('basis') or '').split(';')[0].strip(), 'mo': kk in menonly,
                       'note': note,
                       'src': 'men', 'prices': prices, 'lh': False, 'depts': 0, 'about': about_of(b),
                       'f': b.get('focus') or None, 'fa': b.get('fabric') or None, 'gl': gl or None,
                       'fi': fibre_line(b), 'nt': b.get('notes') or {}, 'nat': natural_of(b), 'cf': clean_of(b), 'cfl': (CF.get(b['name']) or {}).get('clean_with_lyocell')})
    if XOFF: print('women\'s band differs from the blouse-and-sweater mean:', XOFF)
    # Segments (taxonomy ruled 15 Oct 2026: the men's fifteen plus eight new; placements provisional where not high)
    sf = os.path.join(ROOT, 'jobs/returns/brandset_segments_2026-10-15/segments.csv')
    if os.path.exists(sf):
        seg = {r['brand']: r for r in csv.DictReader(open(sf, encoding='utf8'))}
        for b in brands:
            r = seg.get(b['n'])
            if r:
                b['sg'] = r['segment']; b['sg2'] = '' if r['secondary'] == '-' else r['secondary']; b['sgc'] = r['confidence']; b['sgb'] = r['basis']
    LK = load_links(); SO = load_social()
    for b in brands:
        if LK.get(b['n']): b['lk'] = LK[b['n']]
        if SO.get(b['n']): b['so'] = SO[b['n']]
    brands.sort(key=lambda b: unicodedata.normalize('NFKD', b['n']).encode('ascii', 'ignore').decode().lower().lstrip('.'))  # alphabetical within each band
    nb = collections.Counter(b['band'] for b in brands)
    # Other brands (beauty, home, jewelry): store lists only, no tiers (Sebastian, 16 Oct 2026). Read by doors_bhj_2026-10-16.
    other = []
    for job in ('doors_bhj_2026-10-16', 'doors_tel_2026-10-16'):
      wl = os.path.join(ROOT, f'jobs/briefs/{job}/worklist_brands.csv')
      if os.path.exists(wl):
        od = collections.defaultdict(list); counted = {}
        for f in sorted(glob.glob(os.path.join(ROOT, f'jobs/returns/{job}/batch*/return_doors.csv'))):
            for r in csv.DictReader(open(f, encoding='utf8')):
                if r.get('format') == 'own-door' and r.get('status', 'open') == 'open':
                    od[r['brand']].append({'sn': r.get('store_name', ''), 'a': clean(r.get('street', '')), 'c': r.get('city', ''), 's': r.get('state', ''), 'z': clean(r.get('zip', '')), 'v': clean(r.get('venue', '')), 'op': clean(r.get('operator', '')), 'ph': re.sub(r'\D', '', r.get('phone', '') or '')})
        for f in sorted(glob.glob(os.path.join(ROOT, f'jobs/returns/{job}/batch*/return_counts.csv'))):
            for r in csv.DictReader(open(f, encoding='utf8')):
                counted[r['brand']] = r
        # Refreshes of a brand that stays in Other brands (Kendra Scott, 30 Dec 2026): a later read replaces the October door list and count.
        # Only rows under the brand's own banner count; a sister banner (Yellow Rose) is kept apart.
        for rd in sorted(glob.glob(os.path.join(ROOT, 'jobs/returns/refresh_other_*'))):
            rows = list(csv.DictReader(open(os.path.join(rd, 'return_doors.csv'), encoding='utf8')))
            for r in csv.DictReader(open(os.path.join(rd, 'return_counts.csv'), encoding='utf8')):
                counted[r['brand']] = r; od[r['brand']] = []
            for r in rows:
                if r['brand'] in od and r.get('format') == 'own-door' and r.get('status', 'open') == 'open' and r.get('banner_stated', r['brand']) == r['brand']:
                    od[r['brand']].append({'sn': r.get('store_name', ''), 'a': clean(r.get('street', '')), 'c': r.get('city', ''), 's': r.get('state', ''), 'z': clean(r.get('zip', '')), 'v': clean(r.get('venue', '')), 'op': clean(r.get('operator', '')), 'ph': re.sub(r'\D', '', r.get('phone', '') or '')})
        for r in csv.DictReader(open(wl, encoding='utf8')):
            n = r['brand']; c = counted.get(n)
            if n in DROP_OTHER: continue
            seen_addr = set(); st = []
            for x in od.get(n, []):
                if re.search(r'\bspa at\b', x['sn'], re.I): continue
                if any(n == bn and re.search(rx, x['sn']) for bn, rx in DROP_STORE): continue  # a hotel spa is not a store, like a restaurant (ruled 16 Oct)
                # One door per store: the same street and ZIP (Catbird's Wedding Annex is upstairs in Williamsburg), or the
                # same ZIP and phone (Jo Malone lists stores two or three times). Rows with no street or phone are never merged.
                keys = set()
                street = re.sub(r'\s*\(.*?\)', '', (x['a'] or '').lower().split(',')[0]).strip()
                # Airport stores share the airport's street address; the concourse or terminal tells them apart (Tumi at ATL, 20 Oct).
                if re.search(r'\b(concourse|terminal [a-z0-9]|gate|connector|headhouse)\b', (x['a'] or '').lower()):
                    street = (x['a'] or '').lower().strip()
                if street: keys.add(('a', street, x['z'] or x['c'].lower()))
                # Same phone and ZIP is one store only at the same house number: RH's three Greenwich buildings share one phone (20 Oct).
                hn = (re.match(r'\s*(\d+)', x['a'] or '') or [None, ''])[1]
                if len(x['ph']) >= 10 and x['z']: keys.add(('p', x['ph'][-10:], x['z'][:5], hn))
                if keys & seen_addr: continue
                seen_addr |= keys; x = {k: v for k, v in x.items() if k != 'ph'}; st.append(x)
            own = len(st) if c and (c.get('us_own_stores') or '').strip().upper() not in ('NC', 'HELD', '') else None   # held or unread: still counting
            other.append({'so': SO.get(n) or None, 'lk': LK.get(n) or None, 'n': n, 'cat': r['category'], 'own': own, 'none': bool(c and (c.get('us_own_stores') or '').strip().upper() == 'NONE'), 'stores': st, 'tier': tier(own) if own else '',
                          'ne': sum(1 for x in st if x['s'] in NE), 'locator': (c or {}).get('locator_url', '') or '', 'read': (c or {}).get('captured_on', '') or '',
                          'note': (c or {}).get('note', '') or ''})
    TELLS = {}
    tf = os.path.join(ROOT, 'registers/tells.csv')  # tells_2026-11-01, merged by tools/merge_tells.py
    if os.path.exists(tf):
        for r in csv.DictReader(open(tf, encoding='utf8')):
            if r['has_tell'] == 'yes' and r['confidence'] in ('high', 'medium'):
                TELLS[r['brand']] = {'t': r['tell'], 'd': r['description'], 'y': '' if r['since'] in ('ND', 'NC', '') else r['since'],
                                     'u': '' if r['example_product_url'] in ('NC', 'ND', '') else r['example_product_url']}
    for b in brands:
        if b['n'] in TELLS: b['tell'] = TELLS[b['n']]
        b['nt'] = {k: t for k, t in ((k, tidy_note(v)) for k, v in (b.get('nt') or {}).items()) if t}
        b['basis'] = tidy_basis(b.get('basis', ''))
        if b['n'] in BASIS_HAND: b['basis'] = BASIS_HAND[b['n']]
        elif not re.match(r'^(Blouse|Sweater|Basic tee|Men’s shirt|Placed on|No blouse|Shoes start)', b['basis']) and b.get('prices') and b['band'] != 'Pending':
            # a one-off note (Aritzia, GUESS...): lead with the method, keep the note after it (23 Oct 2026)
            ent = [b['prices'][g][0] for g in ('blouse', 'sweater') if isinstance(b['prices'].get(g), list)]
            lead = xbasis(b['prices'], b['band'], round(sum(ent) / len(ent)) if ent else None)
            b['basis'] = lead + ' ' + re.sub(r'(?i)^no blouse or sweater, mean of dress/trousers/outerwear entries \$(\d+)\.? placed by hand \((.*)\)\.?$', r'Placed by hand on its dress, trouser and outerwear prices (\2).', b['basis'])
        b['fi'] = tidy_fi(b.get('fi', ''))
    import build_ws_venn as V
    WST = load_ws_tenants(); nws = 0
    for x in brands + other:
        c = WST.get(V.fold(x['n']))
        if c: x['ws'] = c; nws += 1
    print(f'{nws} brands are WS tenants (of {len(WST)} retail tenant names)')
    data = {'built': datetime.date.today().isoformat(), 'brands': brands, 'other': other, 'ne': NE}
    tpl = open(os.path.join(ROOT, 'app/womens_template.html'), encoding='utf8').read()
    # Version: data/womens_version.json holds it; every --deploy bumps the minor number (1.03 -> 1.04).
    vp = os.path.join(ROOT, 'data/womens_version.json')
    vmaj, vmin = json.load(open(vp))['v'].split('.')
    if '--deploy' in sys.argv:
        vmin = '%02d' % (int(vmin) + 1); json.dump({'v': f'{vmaj}.{vmin}'}, open(vp, 'w')); open(vp, 'a').write('\n')
    tpl = tpl.replace('/*__VER__*/', f'{vmaj}.{vmin}')
    html = tpl.replace('/*__DATA__*/', 'const W = ' + json.dumps(data, ensure_ascii=False) + ';')
    os.makedirs(os.path.join(ROOT, 'dist'), exist_ok=True)
    out = os.path.join(ROOT, 'dist/womens_spectrum.html')
    open(out, 'w', encoding='utf8').write(html)
    print(f'{len(brands)} brands ({sum(1 for b in brands if b["src"]=="men" and not b.get("mo"))} crossovers, {sum(1 for b in brands if b.get("mo"))} men’s only), {sum(len(b["stores"]) for b in brands)} stores, bands {dict(nb)} -> {out} {os.path.getsize(out):,} bytes')
    write_cards(data, tpl)
    write_maggie(data)
    write_spatial(data)
    if '--deploy' in sys.argv:
        # Same route as the men's map: the deploy branch, which the host copies into public_html/mfdb.
        import shutil, subprocess, tempfile
        wt = tempfile.mkdtemp()
        subprocess.run(['git', 'fetch', '-q', 'origin', 'deploy'], cwd=ROOT, check=True)
        subprocess.run(['git', 'worktree', 'add', '-q', wt, 'deploy'], cwd=ROOT, check=True)
        subprocess.run(['git', 'merge', '-q', '--ff-only', 'origin/deploy'], cwd=wt)
        shutil.copy(out, os.path.join(wt, 'womens.html'))
        shutil.copy(out, os.path.join(wt, 'brandset.html'))       # earlier GitHub Pages address, kept working
        shutil.copy(out, os.path.join(wt, 'explorer.html'))       # The Cyprus Brand Explorer (renamed 20 Oct 2026)
        for sub in ('overlaps.html', 'cake-croissant.html', 'ws-cake-croissant.html', 'cards.js', 'cards_data.js', 'maggies-list.html', 'spatial-list.html', 'small-fish.html', 'long-tail.html'):         # companion pages linked from the header (20 Oct 2026); small-fish.html is unlinked, for screenshots (21 Dec 2026)
            shutil.copy(os.path.join(ROOT, 'app/sub', sub), os.path.join(wt, sub))
        open(os.path.join(wt, '.nojekyll'), 'w').close()           # serve the files as they are, no Jekyll pass
        subprocess.run(['git', 'add', 'womens.html', 'brandset.html', 'explorer.html', 'overlaps.html', 'cake-croissant.html', 'ws-cake-croissant.html', 'cards.js', 'cards_data.js', 'maggies-list.html', 'spatial-list.html', 'small-fish.html', 'long-tail.html', '.nojekyll'], cwd=wt, check=True)
        ver = (re.search(r'<b>(v[\d.]+) ·', tpl) or [None, '?'])[1]
        subprocess.run(['git', '-c', 'user.name=mfdb', '-c', 'user.email=mfdb@local', 'commit', '-qm', f'deploy womens {ver}'], cwd=wt)
        subprocess.run(['git', 'push', '-q', 'origin', 'HEAD:deploy'], cwd=wt, check=True)
        subprocess.run(['git', 'worktree', 'remove', '--force', wt], cwd=ROOT)
        print(f'deploy branch updated: womens {ver} -> womens.html')


if __name__ == '__main__':
    main()
