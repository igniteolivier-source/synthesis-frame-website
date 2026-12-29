# Synthesis Frame website migration

Prepared 29 December 2026. This record is public-safe and contains no client records.

## Source and ownership

- Original website remains unchanged at https://synthframe-yjaxu4tj.manus.space/.
- User-provided editable source ZIP is identified and checksummed in `source-manifest.json`. It remains in the authenticated original upload. An independent private Google Drive archive has **not** been confirmed; a chat upload is not an independent backup.
- HTML, CSS and favicon are preserved under `website/`. Six missing original WebP images were recovered from the authorised existing public site, recorded in `recovered-assets.json`, and made local. There is no runtime dependency on Manus.
- Supporting private operating records and delivery-repository material are not included. The delivery repository was not read or changed.
- The Lamdera starter's `lam` branch is the application base. Its source remote is retained as `template` when creating the app.

## Scope preserved

The existing ivory/teal responsive design and public copy are retained. SYNTHESISAI is a human-led AI-supported method, not a software-platform claim. Bounded no-fee Pre-Assessment, conditional 2–3-working-day target, source authority, written paid scope and no funding guarantee all remain. Email, Calendly and LinkedIn contacts are unchanged. Canonical/social metadata point to the proposed new URL, `https://synthesis-frame.sjalq.app/`; this address is **not claimed live** until deployment is verified.

## Technical design

`website/index.html` and `website/styles.css` are the editable source. `python3 scripts/node/build-website.py` generates `src/Website.elm`, `head.html` and local assets in `public/`. The Lamdera frontend renders that semantic markup directly, not through an iframe. Public frontend subscriptions and server messages are disabled. Backend message handling is inert, and RPC endpoints return 404; no login, upload, intake form, analytics or client-data workflow is exposed. Starter implementation and historical tests remain as reference, but are not the public application.

`public/site.html` is an independently recoverable static version. Root-relative asset paths expect normal origin-root hosting. It is not a separate running server.

## Verification and blocker

- Source asset hashes, six images, internal anchor targets, metadata, contact links and no form/tracker assertions pass.
- `lam make src/Backend.elm src/Frontend.elm src/RPC.elm --output=/dev/null` passes.
- `./compile.sh` passes all 105 tests and compilation, including three website-specific checks. Generated brand SVGs use the SVG namespace and case-sensitive `viewBox`.
- `lam doctor` confirms sign-in, hosting Git access and compiler. The owned `synthesis-frame` project was created on 29 December 2026 under the approved account. Production deployment/render verification is recorded separately once complete.
- Static review PortLink could not be created because the deployment has reached its 32-active-link limit. No existing link was revoked. Desktop/mobile rendered verification of the new site remains pending rather than inferred from the original.

## Resume publication

1. Approve the active `lam login` URL supplied in chat; if expired, rerun `lam login --name "Morne Olivier"` and approve the fresh link. Run `lam doctor`.
2. Run `node scripts/node/new-app.js synthesis-frame` **inside the task working copy**. The local safety change configures the new project and refuses to rename this task branch or silently publish it. Do not publish the starter instead of the preserved website.
3. Compile and commit the reviewed task source; integrate the commit into the main project version only when ready. Deploy with `lam deploy` from the main project version. Keep the separate working copy until integration and remote backup are confirmed.
4. Check public HTTP status, page render at desktop/mobile sizes, all six assets, native section anchors, metadata and contact destinations. Confirm no Manus scripts, third-party tracking or client intake.
5. Record actual live URL and commit. Keep the original Manus project and URL intact.

## Recovery limitation

A dedicated website-only GitHub source repository is appropriate independent source backup. The original full ZIP should additionally be archived privately in Drive with its recorded size and SHA-256. Neither public hosting nor an unverified upload alone fulfils that archive requirement.
