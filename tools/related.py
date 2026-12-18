"""Related brands for the men's map (derived at build time, never authored).

Three lanes, each with a strict cutoff; a brand with no good match gets no row.
  shops  - brands sold in the same independent shops (needs MIN_SHOPS shops in common)
  like   - same character: the register dials, weighted so rare ones count more
  up/down- the best "like" match one price tier up and one tier down
Every row carries its reason, so nothing is a black-box score.
"""
import math, collections

BAND_ORDER = ['basic', 'premium', 'accessible', 'trueLux']
# register dials: set only where the brand has a reading, so any value counts as "has it".
SPARSE = ['ivy', 'prep', 'street', 'status', 'finbro', 'ital', 'boat', 'avant', 'briish', 'racquet', 'weird',
          'fren', 'golf', 'ski', 'scandi', 'murica']
# dials scored on every brand, where 1-2 is the baseline: only a 3 or more is a character.
DENSE = ['western', 'rock', 'workwear', 'outdoor', 'surf', 'logo', 'shoes']
FOCUS = ['tech', 'comfort', 'craft', 'style']
MIN_SHARED = 1          # shared character dials needed before a match counts
MIN_SCORE = 0.22        # cutoff (0-1); loosened 18 Dec so every brand has a list
MIN_SHOPS = 2           # shops two brands must share to be called "sold in the same shops"
CAPS = {'shops': 4, 'like': 5, 'step': 2}
FILL_TO = 8             # brands with fewer rows are filled from their own segment, then their own tier


def _vec(rec):
    d = rec.get('dials') or {}
    v = {k: d[k] for k in SPARSE if isinstance(d.get(k), int)}
    v.update({k: d[k] for k in DENSE if isinstance(d.get(k), int) and d[k] >= 3})
    return v


def compute(brands, places):
    n = len(brands)
    vec = {b['name']: _vec(b) for b in brands}
    cnt = collections.Counter(k for v in vec.values() for k in v)
    idf = {k: math.log(n / c) for k, c in cnt.items()}
    band = {b['name']: b['band'] for b in brands}
    seg = {b['name']: (b.get('seg') or {}).get('s') for b in brands}
    foc = {b['name']: b.get('focus') or {} for b in brands}
    shops = {}
    for b in brands:
        reg = b.get('region') or {}
        shops[b['name']] = {i for i in reg.get('s', []) if places[i].get('k') == 's'}

    def like(a, b):
        va, vb = vec[a], vec[b]
        sh = set(va) & set(vb)
        if len(sh) < MIN_SHARED:
            return 0, []
        num = sum(idf[k] * max(0, 1 - abs(va[k] - vb[k]) / 4) for k in sh)
        den = sum(idf[k] for k in set(va) | set(vb))
        s = num / den * len(sh) / (len(sh) + 2)
        if seg[a] and seg[a] == seg[b]:
            s *= 1.15
        fd = [abs(foc[a][k] - foc[b][k]) for k in FOCUS if isinstance(foc[a].get(k), int) and isinstance(foc[b].get(k), int)]
        if fd:
            s *= 0.85 + 0.15 * (1 - sum(fd) / len(fd) / 4)
        why = sorted(sh, key=lambda k: -idf[k] * min(va[k], vb[k]))[:3]
        return s, why

    out = {}
    for a in vec:
        rows, seen = [], {a}
        # lane 1: shared shops
        sh = []
        for b in vec:
            if b == a:
                continue
            c = len(shops[a] & shops[b])
            if c >= MIN_SHOPS:
                sh.append((c, b))
        for c, b in sorted(sh, key=lambda x: (-x[0], -like(a, b)[0], x[1]))[:CAPS['shops']]:
            rows.append([b, 'shops', c]); seen.add(b)
        # lane 2/3: character
        res = collections.defaultdict(list)
        if a in vec and band[a] in BAND_ORDER:
            ia = BAND_ORDER.index(band[a])
            for b in vec:
                if b == a or band[b] not in BAND_ORDER:
                    continue
                s, why = like(a, b)
                if s >= MIN_SCORE:
                    res[BAND_ORDER.index(band[b]) - ia].append((round(s, 3), b, why))
        for d in res:
            res[d].sort(key=lambda x: (-x[0], x[1]))
        k = 0
        for s, b, why in res.get(0, []):
            if b in seen or k >= CAPS['like']:
                continue
            rows.append([b, 'like', why]); seen.add(b); k += 1
        for d, kind in ((1, 'up'), (-1, 'down')):
            k = 0
            for s, b, why in res.get(d, []):
                if b not in seen and k < CAPS['step']:
                    rows.append([b, kind, why]); seen.add(b); k += 1
        # fill: same segment first, then same tier, nearest focus profile first
        if len(rows) < FILL_TO:
            def fd(b):
                x = [abs(foc[a][k] - foc[b][k]) for k in FOCUS if isinstance(foc[a].get(k), int) and isinstance(foc[b].get(k), int)]
                return sum(x) / len(x) if x else 9
            cand = []
            for b in vec:
                if b in seen:
                    continue
                same_seg = bool(seg[a]) and seg[a] == seg[b]
                same_band = band[a] == band[b]
                if same_seg or same_band:
                    cand.append((0 if same_seg else 1, 0 if same_band else 1, fd(b), b, seg[a] if same_seg else None))
            cand.sort()
            for _, _, _, b, sg in cand[:FILL_TO - len(rows)]:
                rows.append([b, 'near', sg or '']); seen.add(b)
        if rows:
            out[a] = rows
    # Reciprocal: if A lists B, B lists A. A missing return row is added with the mirrored kind
    # (A's step up is B's step down), so the two cards always agree. Lists can pass the caps this way.
    mirror = {'shops': 'shops', 'like': 'like', 'near': 'near', 'up': 'down', 'down': 'up'}
    have = {a: {r[0] for r in rows} for a, rows in out.items()}
    add = []
    for a, rows in out.items():
        for b, kind, detail in rows:
            if a not in have.get(b, set()):
                add.append((b, [a, mirror[kind], detail]))
    for b, row in add:
        out.setdefault(b, []).append(row); have.setdefault(b, set()).add(row[0])
    lane = {'shops': 0, 'like': 1, 'up': 2, 'down': 3, 'near': 4}
    for a in out:
        out[a].sort(key=lambda r: lane[r[1]])   # stable: keeps each lane's own ranking
    return out
