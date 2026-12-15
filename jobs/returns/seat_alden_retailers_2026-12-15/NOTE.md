# NOTE — seat_alden_retailers_2026-12-15, the not-shoe-only subset

A cut of the full return, not a new reading. Source: Alden's Authorized Retailers page, https://www.aldenshoe.com/DrawStoreSearch.aspx?PageID=3, read 15 December 2026. US only.

- `retailers_not_shoe_only.csv`: **66 retailers** judged `shoe_only = no`, one row each.
- `stockists_not_shoe_only.csv`: their **87 cards**, same columns as `stockists.csv` in the full return.

Left out: the 16 shoe-only retailers (19 cards) and the 29 not checked (31 cards). The not-checked ones are not "no"; most are clothiers by name but nobody read their sites.

What the 66 are: 54 independents, 10 clothing brands' own stores (Todd Snyder, J Press, J Crew, Buck Mason, Sid Mashburn, Drake's, Nepenthes, Rivay, Stronghold, Tom Beckbe — see `kind`), 1 department store (Nordstrom), 1 online retailer's shop (Huckberry). By the register ruling, brand-owned doors and the department store never enter the register.

Flagged `borderline = yes` (4): Oxford & Derby, Brogue, Stronghold Venice, John Helmer Haberdasher. All four sell clothing or non-shoe goods.

Thin evidence: Nordstrom's site loaded blank (it is "no" by the department-store rule), and Nepenthes' category pages were not opened.

All five of our register shops are in this subset: David Wood, City Workshop, Louie, J.Press, O'Connell's.

Each judgement comes from the retailer's own home page menu and title, read once. `reconcile.py`: 1 name in, 1 exact.
