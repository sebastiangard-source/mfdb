# NOTE: seat_style_groups_2026-11-29

Read 29 November 2026 in the browser. This return replaces both earlier zips.

## What is in it

| File | Rows | Covers |
|---|---|---|
| `return.csv` | 6 | A Day's March, Velasca, Aurélien, Saman Amel, Stòffa (full seating) and Carhartt WIP (prices only) |
| `return_styles.csv` | 518 | Every men's clothing style counted for the five seated brands |
| `dials.csv` | 190 | 38 dials for each of the five |
| `us_presence.csv` | 9 | All nine worklist brands, with the rulings written into the notes |
| `own_doors.csv`, `stockists.csv`, `facts_first.csv` | 3, 8, 9 | Unchanged from the second send |

`reconcile.py`: 10 names in, 10 exact. No empty cells. Every style row passes the enums in `schema_styles.json`.

## Rulings applied (Sebastian, 29 November)

- **Seat:** A Day's March, Velasca, Aurélien, Saman Amel, Stòffa, NR Napoli.
- **Skip:** ARKET, because it does not ship to the US.
- **Drop:** Spacca Neapolis (ties and accessories). Nicola Radano is the founder, not a brand.
- **Aurélien** is confirmed at `aurelien-online.com`.
- **NR Napoli is deferred**, not done: the browser refused page scripts on `nicolaradano.com` and Sebastian said to leave it for now.
- **Not ruled:** the three `us_storefront` values (`own_us_site`, `intl_site_ships_us`, `no_us_sales`). They are still in the file as proposed.

## The census, in one table

| Brand | Styles | With composition | Natural | Synthetic | Cellulosic | With elastane | Largest lead fibres |
|---|---|---|---|---|---|---|---|
| A Day's March | 108 | 107 | 84% | 6% | 9% | 9 | cotton 44, wool 35, lyocell 10 |
| Velasca | 201 | 201 | 98% | 1% | 1% | 14 | wool 84, cotton 61, linen 25, cashmere 12 |
| Aurélien | 116 | 96 | 72% | 10% | 0% | 14 | wool 42, cotton 24, polyester 11 |
| Saman Amel | 11 | 11 | 100% | 0% | 0% | 0 | silk 11 |
| Stòffa | 82 | 82 | 100% | 0% | 0% | 0 | wool 30, cashmere 27, cotton 16 |

All five are one cloth story (`shape` = one). Percentages are of all styles, undisclosed included.

**Named lines that are wholly one thing:**
- Aurélien's Cashwool family (25 styles) is all extrafine merino; its Twill Tech (5 styles) is polyester-led; its Terry Towelling line is 80% cotton, 20% polyester throughout.
- Stòffa's Undyed and Naturally Dyed series are all natural.
- A Day's March's Elephant line (8 styles) is all natural.
- Velasca and Saman Amel name no lines.

`return_categories.csv`, `return_fibres.csv` and `return_lines.csv` (named in `rules_fibre.md`) are **not** in this return. The brief's return list does not ask for them and they can be derived from `return_styles.csv`. Say if you want them built.

## How a style was defined, brand by brand

This is the part most likely to be re-cut, so it is stated plainly.

- **A Day's March:** the site's own six-digit product code. 367 colourways across all listings.
- **Velasca:** name plus product type plus material. The same name in two cloths is two rows. 590 colourways to 201 styles.
- **Aurélien:** the Shopify product type (for example `MEN POLO INTERLOCK`). This is coarser than the others: two cloths under one type collapse to one row, and the row's note says where a second colourway read differently. The row is marked `partial`.
- **Saman Amel:** title without colour.
- **Stòffa:** model plus composition. The same coat in wool and in cashmere is two rows. 122 colourways to 82 styles.

## What I could not settle, and why

- **A Day's March archive.** 28 styles appear only under Archive (past-season stock, still for sale). I left them out of the 108. Rule on whether they count.
- **Velasca's untagged products.** 668 of 1,628 feed products carry no season tag. Most are accessories and shoes, but some are clothing types. I counted only the 590 tagged clothing colourways. They may be unlisted or old.
- **Aurélien compositions.** 20 of 116 styles returned none from the page. One type returned a kidskin composition that looks like it belongs to another jacket; the second colourway's string is filed and the note says so.
- **Saman Amel is mostly not online.** The shop is 15 silk pieces, 14 shoes and 4 belts. The made-to-measure tailoring that is the house has no published prices or cloths. Shirts, trousers and outerwear are `np`. The census and several dials (wool, cashmere, linen) describe a silk resort capsule and are floors, not findings.
- **Founders and founding year** for Velasca and Stòffa are not on the pages read. I did not fill them from memory.
- **Ownership** is not published by A Day's March or Saman Amel.
- **Care lines** were read for A Day's March (every style) and Stòffa (every page), not for Velasca or Aurélien. Their `fuss` scores come from the fabric profile and are marked low.
- **Logo.** Ten product images per brand were not inspected. `logo` is scored from titles and detail text and marked low everywhere.
- **Grailed:** the browser refused navigation to `grailed.com` for every brand. `grailed_url` is `NC` throughout.
- **Vinted:** brand ids found for A Day's March (441074) and Aurélien (444896, not confirmed to be this label). None found for Velasca, Saman Amel or Stòffa on two tries each.
- **`search_url`** is `NC` for four brands: their searches render in the browser and were not tested with a garment word.
- **B Corp and GOTS** were checked only for A Day's March (neither is stated on its sustainability page).
- **Quote for Aurélien** is `NC`: its about page was not read in full.
- **Stòffa composition** is not in the page source or the feed. I tried to find how the page loads it and that action was refused, so I opened all 135 product pages instead. The figures are from the rendered pages.

## Prices

All regular prices. Sales were running at A Day's March (20%), Velasca (20%) and Aurélien; the before-discount figure was taken and checked against a displayed page on each. Stòffa and Saman Amel had no sale. Saman Amel is in euros as shown to a US visitor, not converted. Each row's note lists the judgement calls (casual shirts read as dress shirts, vests and shirt-jackets left out of outerwear, fur and crocodile left out of highs).

Where I read an entry and an elevated version of one staple the basis is `pair`; otherwise `range`. Carhartt WIP is all `range`.

## What the brief got wrong

- **§2's `us_storefront: own_us_site`** fits two of nine brands.
- **Worklist domains** were wrong for Aurélien and Stòffa, and the "Stockholm" and "Paris" beliefs were wrong for both.
- **"Expect 0" US stores** was wrong for Velasca (2) and Stòffa (1).
- **Velasca's kind `footwear`** undersells it: 201 clothing styles against 106 footwear styles.
- **`rules_fibre.md` asks for six files; the brief's return list asks for one.** I followed the brief.
- **The quote rule allows up to thirty words.** I kept every quotation under fifteen.
- **The browser output limit of about 1,000 characters** applies to script results. Page text reads return far more, which is how the style tables were moved.

## Instructions aimed at agents, bot walls, pop-ups

- None found on any page read. No `robots.txt` was opened.
- `stoffa.com` reset the connection (one try). `grailed.com` and scripts on `nicolaradano.com` were refused by the browser.
- Nothing was signed into, added to a cart or submitted.
