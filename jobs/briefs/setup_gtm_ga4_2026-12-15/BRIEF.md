# setup_gtm_ga4_2026-12-15: finish Google Analytics 4 and build the Tag Manager container for projcypr.us/mfdb

**Issued** 15 December 2026 · **Kind** setup · **Returns to** the Spectrum thread · **Replaces** `setup_ga4_2026-12-15`

Read `audit_protocol.md` first. This is a Chrome job in Google Analytics (analytics.google.com) and Google Tag Manager (tagmanager.google.com), signed in as Sebastian. If you cannot run a browser, say so and stop.

## Where it stands

Sebastian has created the Google Analytics account `projcypr.us` and a property named `mfdb`, and Google Tag Manager has given him the container **GTM-PRK58JM8**. The Spectrum thread has put the container's loader into the men's map (`https://projcypr.us/mfdb/`, version 3.92.6); it loads only when the page is opened from projcypr.us. **The pages will send events into the data layer, and the container will turn them into Google Analytics events.** The container is empty. This job finishes the property, then builds the container.

You do not edit any page. The Spectrum thread adds the events to the pages, and Part 3 waits for that.

## The data layer contract

Each page will push one object to `window.dataLayer` for each event, for example:

`dataLayer.push({event: 'brand_open', brand: 'Alden', tier: 'Accessible', segment: 'Heritage', site: 'mens', version: '3.93.0'})`

`event_spec.csv` lists the 13 events, when each fires, and its parameters. `site` is `mens`, `explorer` or `overlaps`. A page opened once with `?internal=1` will add `traffic_type: 'internal'` to every push after that.

## What you return

`settings.csv` (the columns of `settings_template.csv`), `gtm.csv` (the columns of `gtm_template.csv`: one row per variable, trigger and tag, with `status` = `created`, `tested` or `NC`), and `NOTE.md`. Put the **measurement ID** (`G-` and ten characters) at the top of `NOTE.md`.

## Part 1: finish the Google Analytics property (about 25 minutes)

Work in the `mfdb` property under the `projcypr.us` account. Look at what Sebastian made before you change anything, and record in `NOTE.md` what each setting was before you touched it.

1. **Stream.** Confirm there is one web stream and note its URL, stream ID and measurement ID. If the stream URL is not `https://projcypr.us`, **stop and ask Sebastian** before changing it. If there are two streams or two properties called mfdb, stop and ask.
2. **Property details.** Time zone United States, Eastern (Boston); currency US dollar. Change them if they are not.
3. **Enhanced measurement.** Leave **page views** on. Turn **off** scrolls, outbound clicks, site search, video engagement and file downloads: the pages send their own versions of the useful ones. Turn **off** "page changes based on browser history events": the pages use `#brand=` links, which would count as page views.
4. **Privacy.** Google Signals **off**. Advertising features and ad personalization **off**. Event data retention **14 months**. Don't turn on any data-sharing setting beyond what is required, and don't link Google Ads, Search Console or any other product.
5. **Custom dimensions** (Admin > Custom definitions), scope **Event**, one for each parameter in `event_spec.csv` (including `dial`) and for `traffic_type`, with the event parameter name as written. Description: the parameter's use in plain words. Custom metrics are not needed.
6. **Key events** (Admin > Key events > New key event): create by name, though no event has arrived yet: `brand_open`, `brand_link_copy`, `outbound_click`, `map_link_click`, `view_import`.
7. **Internal traffic.** Admin > Data collection and modification > Data filters: create a filter of the type **Internal Traffic**, named `Internal (Sebastian and the team)`, matching the value `internal` on the `traffic_type` parameter, and leave it in **Testing**. Don't activate it; Sebastian will after he has seen his own visits.
8. **BigQuery (optional, ask first).** A free daily export gives the raw event list that Google Analytics reports hide when counts are small. It needs a Google Cloud project. **Don't create a Cloud project or enable billing.** If Sebastian already has a project, ask him whether to link it; otherwise write `declined` or `not offered` in `bigquery_link`.

## Part 2: build the Tag Manager container (about 45 minutes)

Work in container `GTM-PRK58JM8`, in its default workspace. **Do not publish** until Sebastian says so (see the end of this part).

1. **Variables.** Create one Data Layer Variable per row of `gtm_template.csv` of kind `variable` (data layer version 2), named `dlv - <parameter>`. Don't turn on built-in variables beyond the page ones that are on by default.
2. **The Google tag.** Create a **Google tag** with the measurement ID from Part 1, fired on **Initialization - All Pages**, with page view sending left on. Under its configuration, add a field `traffic_type` set to the `dlv - traffic_type` variable so the internal filter can work; leave all other fields at their defaults.
3. **Triggers.** One **Custom Event** trigger for each event in `event_spec.csv`, event name exactly as written, named `ce - <event>`, matching "Equals", not a regex.
4. **Event tags.** One **Google Analytics: GA4 Event** tag per event: configuration = the Google tag's measurement ID, event name exactly as in `event_spec.csv`, event parameters taken from the matching `dlv - ` variables (each parameter named as in the spec), trigger = the matching `ce - ` trigger. Add `traffic_type` as a parameter on every event tag, from `dlv - traffic_type`.
5. **No other tags.** Don't add any advertising, remarketing, Facebook, LinkedIn, heat-map or Custom HTML tag, and don't import a community template. Don't enable any consent or "Zoom" feature the container offers. Only the tags above.
6. **Preview what you can.** Open Tag Assistant (Preview) on `https://projcypr.us/mfdb/` and confirm that the container loads and the Google tag fires on Initialization, and that a `page_view` reaches Google Analytics (Admin > DebugView, or Reports > Realtime). The event tags can't be tested until the pages push events: mark them `created`, not `tested`.
7. **Publish only when told.** When everything above is created and the page view check passes, name the version `Spectrum base 2026-12-15` and **stop**, with the workspace saved and not submitted. Ask Sebastian to say yes; then Submit > Publish. If he is not there, leave it saved and say so.

### Rules for Parts 1 and 2

- **Sign-in is Sebastian's.** If Google asks for a password, a code or a security check, stop and say so; don't type it or look for a way around it. If a terms-of-service box needs ticking, ask Sebastian to do it himself.
- **Touch nothing else.** Don't change another account, property or container, any user's access, or any billing. Don't add or invite users.
- Anything the interface doesn't offer, or offers differently from the steps, is `NC` with a line in `NOTE.md` saying what you saw. Don't guess.
- Don't paste a tag into a page and don't edit a file.

## Part 3: check the events arrive (held)

**Don't start Part 3 until Sebastian says the pages push events.** The Spectrum thread will name the version. Then:

1. Open Tag Assistant (Preview) on the page, and Google Analytics DebugView. Open `https://projcypr.us/mfdb/?ga_debug=1`.
2. Walk the list in `event_spec.csv` on the men's map and on the Explorer, one event at a time: open a brand, copy a brand link, click a brand's website, click a store's map link, move a tier slider, change a filter, search, open the store index, use reset everything (Explorer). For each, say whether the tag fired in Preview and whether the event appeared in DebugView, with its parameters.
3. Check that the five key events show as key events in Reports > Engagement > Events.
4. Open the page once with `?internal=1`, open a brand, and confirm that event carries `traffic_type = internal`.
5. Return a table: `event, page, tag fired (yes | no), appeared in Google Analytics (yes | no | partly), parameters seen, note`. Part 3 is read-only: use the pages as a visitor would and follow no link to a purchase or a sign-in.

## Files

`event_spec.csv`, `settings_template.csv`, `gtm_template.csv`, `audit_protocol.md`.

## Time box

About seventy minutes for Parts 1 and 2, and about forty-five for Part 3 later. Past the limit, return what you have with `NC` on the rest, and say so.
