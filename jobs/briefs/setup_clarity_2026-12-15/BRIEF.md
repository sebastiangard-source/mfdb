# setup_clarity_2026-12-15: a Microsoft Clarity project for projcypr.us/mfdb

**Issued** 15 December 2026 · **Kind** setup · **Returns to** the Spectrum thread

Read `audit_protocol.md` first. This is a Chrome job at clarity.microsoft.com (and, in Part 2, tagmanager.google.com), signed in as Sebastian. If you cannot run a browser, say so and stop.

## Why

The Spectrum pages are served from `https://projcypr.us/mfdb/`. Google Analytics, set up in another job, will count which brands and dials people use. Microsoft Clarity is free and adds what it cannot: recordings of a visit, so we can see where people hesitate, and heatmaps of where they click. The Spectrum is one page on which panels and cards open over each other, so the recordings will be worth more than the heatmaps. You do not edit any page.

## What you return

`settings.csv` (the columns of `settings_template.csv`) and `NOTE.md`. Put the **Clarity project ID** at the top of `NOTE.md`.

## Part 1: the Clarity project (about 20 minutes)

1. **Sign in.** Open clarity.microsoft.com. Sebastian signs in himself (a Microsoft or Google or Facebook account; ask him which he wants to use, and write it in `microsoft_account_used`). If a password, a code or a security check appears, stop and say so; don't type it or look for a way around it. If a terms or consent box appears, ask Sebastian to read and tick it himself.
2. **Look before you create.** If projects already exist, list them in `NOTE.md`. If one is for projcypr.us or mfdb, **stop and ask** whether to use it.
3. **New project.** Name `mfdb`, website `https://projcypr.us/mfdb/`, category Other. Note the project ID (about ten characters). When Clarity offers an install method, choose **Install manually** or **Google Tag Manager**, whichever shows the project ID without asking you to paste a tag anywhere.
4. **Masking.** Settings > Masking: choose **Balanced**. Don't turn on any setting that captures keystrokes, form contents or clipboard text.
5. **Everything else.** Leave cookies at the default. Leave the Copilot and other AI features, advertising and marketing integrations, and any sharing with Microsoft Advertising **off**. Don't invite users, and don't change another project or the account's billing or settings.
6. **Google Analytics link.** Don't link it. Ask Sebastian; link only if he says yes (Settings > Setup > Google Analytics), and write what he said.
7. **Block Sebastian's own visits.** Ask him for the IP address to block and enter it under Settings > Setup > Block IP addresses (or the nearest setting). Don't look the address up yourself. Write `declined` if he would rather not.

## Part 2: install it through Tag Manager (held)

**Don't start Part 2 until Sebastian says the Tag Manager thread has finished.** That thread is building the Google tag and the event tags in container `GTM-PRK58JM8`, and two threads in one workspace overwrite each other. When he says go:

1. Open the container and **check the workspace is saved with no unpublished changes from the other job**; if the workspace shows changes you did not make, **stop and ask Sebastian** whether it has been published.
2. Add the **Microsoft Clarity Official** tag from the Community Template Gallery (the one community template allowed; no other template, and no Custom HTML tag). Project ID from Part 1, trigger **All Pages**.
3. Name the tag `Microsoft Clarity`, save the workspace, preview it with Tag Assistant on `https://projcypr.us/mfdb/`, and confirm the tag fires. **Don't publish.** Sebastian publishes, or says yes and you do.
4. After it is published, open the page, open a brand, move a dial and type in the brand search box. In Clarity, look for the visit (recordings can take up to about two hours; the Setup page shows whether data is flowing). When the recording appears, check that the typed search text is masked. If it is not, change masking to **Strict** and say so.

## Rules

- **Sign-in and terms are Sebastian's.** Don't type a password or code, and don't accept terms for him.
- **Touch nothing else.** Another project, another container, any user's access, or any billing.
- Anything the interface doesn't offer, or offers differently from the steps, is `NC` with a line in `NOTE.md` saying what you saw. Don't guess.
- Don't paste a tag into a page and don't edit a file. Part 2 is read-only on the live pages: use them as a visitor would, and follow no link to a purchase or a sign-in.

## Time box

About twenty minutes for Part 1, and about twenty for Part 2 later (the recording can take up to two hours to appear, so don't wait on it: return what you have and say the masking check is pending).
