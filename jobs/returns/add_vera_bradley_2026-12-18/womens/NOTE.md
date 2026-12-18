# seat_vera_bradley_2026-12-18 — NOTE

One brand, `Vera Bradley`. Read 18 December 2026 in Chrome on the brand's own US site (`verabradley.com`, Shopify, `Shopify.currency` USD at rate 1.0, country US) and its own locator (`stores.verabradley.com`). `reconcile.py`: 1 name in, 1 exact, 0 to rewrite, 0 unmatched. No bot check appeared. Nothing on any page was addressed to an AI agent. The map was not touched.

Returned: `prices.csv`, `doors_counts.csv`, `doors.csv` (115 rows), `facts.csv`, `dials.csv`, `styles.csv` (19 rows), this note.

## Headline

- **Clothing is 19 styles, all sleepwear or sherpa fleece.** No tee, no sweater, no jeans, no trousers, no dress. `band_proposed` is `NC`.
- **Blouse cells are a stand-in** (button-front pajama tops, $35–$45 regular). Say no and they become `NONE`; nothing else changes.
- **115 own doors on the locator: 26 full-line, 89 outlet**, all open. The locator also lists 2,173 stockists, left out.
- **Independent and single-brand**: Vera Bradley, Inc. (Nasdaq: VRA); Pura Vida was sold on 31 March 2025.

## Bags and accessories prices (regular price, US site)

Regular price is the compare-at price where one exists; the selling price on the day is in brackets. Entry and top are own-line, in-stock products, leaving out licensed collaborations, "Outlet"-titled styles and luggage sets (those extremes are in the line under the table).

| Category | Entry | Entry product | Top | Top product |
|---|---|---|---|---|
| Tote | $25 (selling $15) | [Woodlark Tote Bag, cotton](https://verabradley.com/products/woodlark-tote-5044523485) | $270 | [Original Vera Tote, leather](https://verabradley.com/products/original-vera-tote-5525120137) |
| Backpack | $65 (selling $45) | [Lorman Sling Backpack, lightweight nylon](https://verabradley.com/products/lorman-sling-backpack-5225220089) | $295 (selling $147.50) | [Chancery Backpack, leather](https://verabradley.com/products/chancery-backpack-5025722530) |
| Crossbody | $40 (selling $24) | [Woodward Small Belt Bag, Featherweight](https://verabradley.com/products/woodward-small-belt-bag-5034623453) | $195 (selling $97.50) | [Foxbury Crossbody, leather](https://verabradley.com/products/foxbury-crossbody-5249221394) |
| Wallet / small leather goods | $25 (selling $15) | [Clip & Zip Wristlet, Premium Cotton](https://verabradley.com/products/clip-and-zip-wristlet-5619424252) | $145 (selling $72.50) | [Travel Wallet, leather](https://verabradley.com/products/travel-wallet-5222020137) |
| Luggage / travel bag | $105 (selling $63) | [Original Duffel Bag, Featherweight](https://verabradley.com/products/original-duffel-bag-5018023453) | $305 | [29" Adair Spinner, polycarbonate](https://verabradley.com/products/29-adair-spinner-5212420447) |

Outside those rules: the cheapest "Outlet"-titled or licensed pieces are a $19 wristlet, a $29 belt bag, a $49 sling backpack and a $69 travel duffel; the Nested 3 Pc. Luggage Set is $845. The core quilted-cotton pieces sit in the middle: Original Vera Tote in Premium Cotton $135, Large Bancroft Backpack $155–$185, Large Original Duffel $115–$140.

**Band, one sentence:** on bag prices this reads **Premium** — the quilted cotton core runs about $65–$185 regular and leather tops out under $300 — and Sebastian rules.

## What was read

- **Catalogue.** `/products.json` to an empty page 7: 1,438 colourway records (250, 250, 250, 250, 250, 188, 0), one vendor. Reconciled to `/collections/apparel`: 53 records = feed Sleepwear 34 + Outerwear 4 + Footwear 15 (the two Travel Slippers records sit under travel accessories). No collection exists at `tops`, `tees`, `sweaters`, `dresses`, `shoes`, `pajamas`, `loungewear` or `clothing`.
- **Clothing, a census.** All 55 apparel and footwear product pages fetched; composition comes from the Specifications block of the product page (it is not in the feed description). 38 clothing records collapse to 19 styles on the house's product-group code.
  - 11 styles state a percentage (8 at 100% cotton, 3 at 100% polyester).
  - 5 give a fibre name only ("in Cotton", "in Viscose"). They are counted as compositions under the named-fibre rule, with `lead_pct` `ND`. One of them (Long-Sleeved Shirt & Pants PJ Set) has a brand staff reply in the page Q&A saying 100% cotton.
  - 3 fleece robes state no fibre: `undisclosed`.
  - Result: natural 63%, synthetic 16%, cellulosic 5%, undisclosed 16% of 19 styles. No named line reaches five styles except Cozy Collection (16 of 19), which is the whole apparel line under another name, so no line verdict is offered.
- **Prices.** Compare-at was checked against the rendered page on more than two products: the PJ set page shows "FULL PRICE · $80" beside "30% OFF · $56"; clearance pages show the regular price struck through.
- **Stores.** All 51 entries in the locator's state list, through its own state search. Totals: 26 full, 89 outlet, 2,173 specialty, 2,288 rows. Puerto Rico returns nothing. Own stores are in 34 states.
- **Facts.** The site's about, brand history, materials, corporate responsibility and supply chain pages; the FY2026 Form 10-K; B Corp directory (exact phrase, 0 results); GOTS database (no records); Vinted brand page (id 13365) and its women's filter; The RealReal designer page (exists, 1 item).
- **Craft, bags included.** 23 bag and accessory pages across every material, plus the 38 clothing pages: none states a country of origin, a factory or a maker. The site names materials (Premium Cotton, Featherweight, Performance Twill, leather "from premium American hides", recycled polyester on NFL ReActive styles; Featherweight pages say the exterior is 100% pre-consumer recycled nylon). The 10-K gives third-party manufacturers mainly in Cambodia, Vietnam, Indonesia, China and the Philippines, and about 53% of sales from cotton-based materials. Proposed craft 2.

## What could not be read, or was not

- **`fab_*` scores and `proposed_tech`: `NC`.** The folder has a rubric for craft only. The counts to score from are in `fab_basis`.
- **Concessions.** The locator has three types (Brand, Outlet, Independent Retailers). Department-store rows (about 220 Dillard's, 29 Von Maur, 5 Belk) are typed Independent Retailers with nothing to say whether any is a shop-in-shop. `us_concessions` is `NONE` on that basis, not because someone checked the stores.
- **Store status** is inferred: every own-store row carries regular weekly hours and none is flagged opening or closed. The locator has no status field.
- Not opened: the FY2025 CSR report and Supplier Code of Conduct PDFs, the 16 pages of the Holiday Catalog flipbook (`lookbook_womens` is `NC`), the "View Legal Label" links on slipper pages.
- `pronunciation` `NC`, `quote_date` `np`: neither is on the site.
- The 10-K was read from a stored copy dated 1 April 2026, first 100,000 characters (Item 1). Item 2 Properties was not reached.

## What the brief got wrong

- **"Some wraps and scarves" as clothing-adjacent.** There are no wraps. Scarves are seven silk squares filed under accessories; not counted, as instructed.
- **The eight-garment pass barely applies.** Five garments are `NONE` outright and a sixth is a stand-in. A band from garments would have been a confident wrong answer, so none is proposed.
- **Trousers.** Pajama Pants exist ($40 regular), but the brief allows stand-ins for tee and blouse only, so trousers are `NONE`. If pajama tops count as blouses, the same logic would count these; the rule should say one way or the other.
- **"Loungewear."** The house has no such category. Apparel is Sleepwear, Outerwear and Slippers & Socks.
- **Outlets "kept separate" is not how the site works.** See below.
- **`rules_garment_links.md` is written for men's listings.** The brand is women's only, so the men's-only test was not applicable; the links are the site's own Apparel menu pages.

## What does not fit

- **The outlet is folded into the main site.** 41 feed records carry "Outlet" in the title (Disney Outlet Fleece Robe, Disney Outlet Essential Sling Backpack) and many carry a "VBOO Eligible" tag beside "VBUS Eligible". There is no separate outlet store online and `/collections/outlet` is a 404. Made-for-outlet product is therefore inside the prices above unless excluded by title, which is what the bags table does.
- **Fleet moved since the 10-K.** 31 January 2026: 29 full-line, 86 outlet. Locator today: 26 and 89. Same total of 115, three fewer full-line and three more outlets. One door shows the seam: Fashion Outlets of Chicago (store 4081) is listed under the banner "Vera Bradley" but is typed outlet, and its own page is titled Vera Bradley Outlet.
- **A branded door the company does not run.** "Vera Bradley by Areas", Concourse D, Hartsfield-Jackson Atlanta, is on the locator as an Independent Retailer. It is not in `doors.csv`. Hudson and Paradies airport shops are listed the same way.
- **Half the range was on promotion.** 727 of 1,438 records carry a `fullprice` tag; the rest were at 40% off clearance, 50% off leather or a holiday deal. Selling prices on the day run well under the regular prices filed.
- **Licensing is a large share.** Disney, NFL, Harry Potter, Wicked, Hello Kitty, Peanuts, Star Wars and Gilmore Girls collaborations run through every category, clothing included (8 of 19 clothing styles).
- **Third-party pointers, not filed.** Local press on 16–17 December 2026 reports zoning approval for an outlet store inside the Stonebridge Road distribution centre and a headquarters move to Electric Works in downtown Fort Wayne. Neither is on the locator or the site, so there is no `opening` row.

## Sources

- https://verabradley.com/products.json (feed) and https://verabradley.com/collections/apparel
- https://stores.verabradley.com/ (state search; data route `/umbraco/api/location/getlocationsinstate`)
- https://verabradley.com/pages/about-us · /pages/brand-history · /pages/materials · /pages/corporate-responsibility · /pages/supply-chain
- https://www.sec.gov/Archives/edgar/data/1495320/000162828026021640/vra-20260131.htm (FY2026 Form 10-K)
- https://www.bcorporation.net/en-us/find-a-b-corp/ · https://global-standards.org/suppliers/certified-suppliers
- https://www.vinted.com/brand/13365-vera-bradley · https://www.therealreal.com/designers/vera-bradley
