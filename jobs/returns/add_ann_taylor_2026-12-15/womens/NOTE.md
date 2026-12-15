# seat_ann_taylor_2026-12-15 — NOTE

Read 15 December 2026 in Chrome on https://www.anntaylor.com (US). One brand, `Ann Taylor`. `reconcile.py`: 1 exact, 0 to rewrite, 0 unmatched.

## The bot check never appeared

No "Press & Hold" page was shown at any point: several hundred requests (category listings, about 110 product pages, 224 store pages), one at a time. The October assumption that Ann Taylor would block like LOFT did not hold today.

## What was read

- **Prices** — all eight garments, `status` complete. Regular price taken from `originalPrice` in each product page's data layer; checked on 22 product pages and equal to the highest tile price every time.
- **Stores** — both directory pages and all 224 store pages: 96 Ann Taylor, 128 Ann Taylor Factory Store. All open.
- **Facts** — partial. Founding, owner, quote, lookbook, Vinted, TheRealReal and B Corp read; founders `np`; GOTS and lookbook season `NC`.
- **Dials and styles** — 80-style stratified sample, composition read on every page (75 state one, 5 do not). Craft facts read. Fabric scores and tech score `NC`.

## What could not be read, or was not

- **Fabric scores and `proposed_tech`** — no scale for either came in the folder (`rubric_craft.txt` covers craft only). Evidence is in `fab_basis` and the `tech_*` cells; the scores are `NC`.
- **GOTS** — database not searched.
- **Founders** — not named on anntaylor.com or the KnitWell pages. A third-party page names Richard Liebeskind and New Haven; pointer only.
- **Sycamore Partners** — not named on the KnitWell pages read, and sycamorepartners.com/portfolio served a login screen. The link rests on Sycamore's 30 August 2023 PR Newswire announcement, seen as a search result and not opened.
- **Zip search** — the locator's zip search returned "no stores within range" for 10010 at 25 miles, although the directory lists 141 Fifth Avenue, 10010. The directory was used instead; the zip search was not cross-checked further.
- **Department-store channel, Petites and Tall trees, Ann Taylor Factory prices** — not looked at.

## What the brief got wrong, or what reads oddly

1. **The band rule says Basic, and that looks wrong.** Tee entry is $34.50 and the cheapest woven shirt is $69.50, so "core tee ≤ $35 and core blouse < $80" is met. But the tee is a single online-exclusive style 50 cents under the line (the next is $39.50), the cheapest item named a blouse is $84.50, jeans start at $119, dresses at $149 and coats at $209. The mean of blouse entry and sweater entry is $69.50–$84.50 depending on the pick, which is Premium. `band_proposed` is Premium; this is Sebastian's call.
2. **No tee or blouse category.** Both live inside Tops and Blouses (413 styles). Tees were picked by title (21 styles); both listing links are the parent category.
3. **"Many Ann Taylor stores share a unit with LOFT"** — no store page says so. The only LOFT mention on any of the 224 pages is Wrentham Factory, described as across from LOFT Outlet.
4. **"The locator has been a store-by-store page"** — there is now a full directory at `/store/directory`, with a second at `/store/directory/factory`.
5. **"All Clothing" is not all clothing.** The site counter says 1,739 items; 1,736 product codes came back, including 120 shoes, about 330 accessories and jewellery, and 16 Haven Well Within styles (a KnitWell sister brand sold as "Brand We Love"). Clothing homed in the 11 Clothing categories is 1,248.
6. **Suits overlaps everything.** The Suits listing shows 273 tiles but only 205 styles are homed there; it holds blazers, pants, skirts, dresses and shell tops. Styles were assigned by garment, and `category_house` keeps the house label.

## What does not fit

- **Ownership traces are stale on the site.** Footer: "©2026 Premium Brands Opco LLC"; JSON-LD `legalName` "Premium Brands"; the Investors link still goes to ascena.com.
- **Everything is on promotion.** Every tile shows 30% off full price or an extra 50% off sale. The first price shown is never the regular price.
- **Factory is the bigger fleet**: 128 Factory stores to 96 Ann Taylor stores. Several Factory stores are not in outlet centres (12 N Wabash Ave, Chicago; Austin Street, Forest Hills; University Station, Westwood; Federal Plaza, Rockville). All 128 are filed as `outlet` on the banner.
- **Fibre.** Of 79 sampled clothing styles, 60 are synthetic-led (56 polyester), 12 natural-led, 2 cellulosic-led, 5 undisclosed. Jeans and shorts are the only natural-led categories. Suiting cloth names (Seasonless Stretch, Bi-Stretch, Fluid Crepe, Classic Canvas) are all polyester-led blends with viscose and spandex.
- **Lines.** Weekend is the only line that is not all synthetic: 10 sampled, 5 natural-led, 4 synthetic-led, 1 undisclosed. Studio Collection (8 styles in the range, silk) did not fall in the sample.
- **Page defects.** One product page (849264) has a care code where the composition should be; one composition (840550) sums to 97; one sampled "sweater" is a wrap scarf.
- **Craft.** 79 of 80 product pages say "Imported" and none names a country, maker or mill. Proposed craft 1.

## Files

`prices.csv` · `doors_counts.csv` · `doors.csv` (224 rows) · `facts.csv` · `dials.csv` · `styles.csv` (80 rows) · `NOTE.md`
