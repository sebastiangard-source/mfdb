# setup_ga4_2026-12-15: a Google Analytics 4 property for projcypr.us/mfdb

**Issued** 15 December 2026 · **Kind** setup · **Returns to** the Spectrum thread

Read `audit_protocol.md` first. This is a Chrome job in Google Analytics (analytics.google.com), signed in as Sebastian. If you cannot run a browser, say so and stop.

## Why

The Spectrum pages (the men's map, the Cyprus Brand Explorer at `brandset.html`, the overlaps page and the shop and sub pages) are served from `https://projcypr.us/mfdb/`. We have no measurement of how they are used. Sebastian and the Spectrum thread settled on a set of events on 5 November: which brands people open, whether the tiers and filters make sense to them, whether the publish-and-share loop works, and whether the store data gets used. This job sets up the Google Analytics side: the property, the data stream, the settings, the custom dimensions and the key events. **The Spectrum thread then writes the tag and the events into the pages.** You do not edit any page, and you do not need a page to be tagged to finish Part 1.

## What you return

`settings.csv` (the columns of `settings_template.csv`, one row per setting, filled), and `NOTE.md`. The one value the Spectrum thread cannot do without is the **measurement ID** (`G-` and ten characters). Put it at the top of `NOTE.md` as well.

## Part 1: set up the property

Work in this order. **Look before you create.**

1. **List what exists.** Open Admin and list every account and property Sebastian's login can see, with its stream URLs. Write them in `existing_properties_seen`. If a property or stream already exists for projcypr.us, **stop and ask Sebastian** whether to use it. Don't create a second one.
2. **Account and property.** Use an existing account if there is one for Cyprus or WS Development; if there is none, ask Sebastian for a name before creating one. Create a property named `Cyprus Spectrum (projcypr.us/mfdb)`, time zone United States, Eastern (Boston), currency US dollar. Skip the business questions the wizard offers where it lets you; where it requires an answer, choose the plainest (industry: Business and industrial markets or Shopping, size: small, objective: Examine user behavior).
3. **Web data stream.** Add one web stream: URL `https://projcypr.us`, name `projcypr.us`. A stream covers a domain, not a folder; the tag will be placed only on the `/mfdb` pages, so only they will report. Note the stream ID and the measurement ID.
4. **Enhanced measurement.** Leave **page views** on. Turn **off** scrolls, outbound clicks, site search, video engagement and file downloads: the pages send their own versions of the useful ones, and the automatic ones would double-count or add noise. Turn **off** "page changes based on browser history events": the pages use `#brand=` links, which would count as page views.
5. **Privacy settings.** Google Signals **off**. Advertising features and ad personalization **off** (where the wizard offers them). Data retention for event data: **14 months**. Don't turn on any data-sharing setting in Admin > Data collection and modification > Data collection beyond what is required. Don't link Google Ads, Search Console or any other product.
6. **Custom dimensions** (Admin > Custom definitions), scope **Event**, one per row of the list below, with the event parameter name as written: `brand`, `tier`, `segment`, `site`, `version`, `destination`, `kind`, `filter`, `value`, `level`, `name`, `cut`, `query_length`, `results`, `brands`, `shop`, `state`. Description: the parameter's use in plain words. **Custom metrics** are not needed.
7. **Key events** (Admin > Key events > New key event): create by name, even though no event has arrived yet: `brand_open`, `brand_link_copy`, `outbound_click`, `map_link_click`, `view_import`. These are the `key_event = yes` rows of `event_spec.csv`; the other events stay ordinary.
8. **Internal traffic.** Admin > Data collection and modification > Data filters > create a filter of the type **Internal Traffic**, named `Internal (Sebastian and the team)`, matching the parameter value `internal` on the `traffic_type` event parameter, and leave it in **Testing**. Do **not** activate it; Sebastian will after he has seen his own test visits in DebugView. (The pages will set `traffic_type` to `internal` when a visitor opens any page once with `?internal=1`.)
9. **BigQuery (optional, ask first).** A free daily export to BigQuery gives the raw event list that GA4's reports hide when counts are small. It needs a Google Cloud project. **Don't create a Cloud project or enable billing.** If Sebastian already has a project, ask him whether to link it; if he says yes, link it (daily export, events only), otherwise write `declined` or `not offered` in `bigquery_link`.

### Rules for Part 1

- **Sign-in is Sebastian's.** If Google asks for a password, a code or a security check, stop and say so; don't type it or look for a way around it. If a terms-of-service box needs ticking (the Google Analytics terms, the data processing terms), **ask Sebastian to do it himself**. Don't accept on his behalf.
- **Touch nothing else.** Don't change another account or property, any user's access, or any billing. Don't add or invite users.
- **Don't paste the tag into any page,** and don't edit any file. The Spectrum thread does that.
- A setting the interface doesn't offer, or offers differently from the steps above, is `NC` with a line in `NOTE.md` saying what you saw. Don't guess.

## Part 2: check the events arrive (held)

**Don't start Part 2 until Sebastian says the pages are tagged.** The Spectrum thread will name the version and the test address. Then:

1. Open `https://projcypr.us/mfdb/?ga_debug=1`, and in GA4 open Admin > DebugView. Confirm the page_view appears with `site` and `version`.
2. Walk the list in `event_spec.csv` on each of the men's map and the Explorer, one event at a time: open a brand, copy a brand link, click a brand's website, click a store's map link, move a tier slider, change a filter, search, open the store index, use reset everything (Explorer). For each, say whether the event appeared in DebugView, with which parameters, and whether they match.
3. Check that the five key events show as key events (they count in Reports > Engagement > Events with the key event flag).
4. Open the page once with `?internal=1`, then open a brand, and confirm that event carries `traffic_type = internal`.
5. Return a table: `event, page, appeared (yes | no | partly), parameters seen, note`.

Part 2 is read-only: use the pages as a visitor would and do not follow any link to a purchase or a sign-in.

## Files

`event_spec.csv` (the 12 events, when they fire, their parameters, which are key events), `settings_template.csv`, `audit_protocol.md`.

## Time box

About forty-five minutes for Part 1; Part 2 about the same, later. Past the limit, return what you have with `NC` on the rest, and say so.
