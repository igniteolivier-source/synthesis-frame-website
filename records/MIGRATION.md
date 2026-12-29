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
- Local Lamdera root rendered at 1440×1000 and 390×844: all six images loaded; no horizontal overflow (scroll width equals viewport); no forms; both brand SVGs have the SVG namespace, `viewBox="0 0 44 44"`, and 39px/33px rendered widths. Desktop/mobile screenshots showed no obvious overlap or missing images. Section links update the hash, but completed native scrolling still needs verification because measurements were taken during page reload.
- The short local preview was stopped. Lamdera live reported binding `0.0.0.0`; it is not left running, and no PortLink or alternate tunnel was created.
- The assigned public URL currently returns the Lamdera **first-deploy placeholder**, not the website. Project registration is `ok`, version is `0`, and deploy list is empty.
- Initial deploy attempts passed compilation, Evergreen and configuration checks but the shared key resolved to the user's other owned account, `igniteolivier@gmail.com`, and hosting returned `no user with that username`. Re-registering that same key did not resolve it.
- The supported solution was an **additional project-only deploy key** registered through `lam api agentApply` `add_ssh_key`, label `synthesis-frame-project-only`, project `synthesis-frame`, under approved owner `synthesisframe@gmail.com`. The private key stays in the user's credential store at `~/.ssh/lam_synthesis_frame_ed25519`; it is not in Git. The original shared key was not changed or deleted. `~/.lam/ssh_config_synthesis_frame` copies Lam's generated pinned-host/proxy settings unchanged except for that key's IdentityFile. Its Git access test now correctly authorizes `synthesisframe@gmail.com synthesis-frame` and succeeds. No access bypass or server-internal changes were used.
- Use `bash scripts/deploy-website.sh` for future website deploys so this project's restricted key is selected explicitly. It honors Lam's supported `GIT_SSH_COMMAND` interface; the account token and SSH keys remain outside the repository.
- The new key resolved authorization: two production builds were accepted as `synthesisframe@gmail.com`. Both passed production compilation/configuration but failed in hosting's frontend packaging stage. The error is `I ran into the following issue when trying to package the Frontend JS`; the attached esbuild output nevertheless reports a generated ~199–200kB frontend bundle, sourcemap and `Done in 37–45ms`. Local reproduction of the suggested esbuild command succeeded. The unused starter `elm-pkg-js-includes.js` was preserved as inactive reference; removing it from the public build did not change the hosting failure. Latest failed source: `e37e827c141c123d38dcca01057a6a447c9491c8`, build run `2026-12-29T09-44-18-035Z`. Stop at this reproducible packaging-stage service issue; no host-service modification was attempted. The assigned root still serves the first-deploy placeholder and `/styles.css` returns 404, not a live website.
- Dedicated public-safe GitHub source is independently backed up at `igniteolivier-source/synthesis-frame-website`, branch `main`. Its initial snapshot has no inherited history; GitHub secret protection was retained. Version-1 Evergreen files are pushed too. The current source scan found zero common credential/private-key patterns in 153 tracked paths; runtime `.lamdera-cli.json` is excluded. Starter attribution and MIT license remain. The inactive starter CI file is reference-only because the current GitHub grant lacks workflow scope.
- `npm audit fix --ignore-scripts` updates development-tool transitive dependencies without forced major upgrades; follow-up audit reports zero vulnerabilities.

## Resume publication

1. Approve the active `lam login` URL supplied in chat; if expired, rerun `lam login --name "Morne Olivier"` and approve the fresh link. Run `lam doctor`.
2. Run `node scripts/node/new-app.js synthesis-frame` **inside the task working copy**. The local safety change configures the new project and refuses to rename this task branch or silently publish it. Do not publish the starter instead of the preserved website.
3. Compile and commit the reviewed task source; integrate the commit into the main project version only when ready. Deploy with `lam deploy` from the main project version. Keep the separate working copy until integration and remote backup are confirmed.
4. Check public HTTP status, page render at desktop/mobile sizes, all six assets, native section anchors, metadata and contact destinations. Confirm no Manus scripts, third-party tracking or client intake.
5. Record actual live URL and commit. Keep the original Manus project and URL intact.

## Recovery limitation

A dedicated website-only GitHub source repository is appropriate independent source backup. The original full ZIP should additionally be archived privately in Drive with its recorded size and SHA-256. Neither public hosting nor an unverified upload alone fulfils that archive requirement.

## 29 December 2026 — packaging diagnosis and interim live URL

### Host packaging failure (Lamdera `synthesis-frame.sjalq.app`)

Reproduced under owner `synthesisframe@gmail.com` with project-scoped deploy key (`scripts/deploy-website.sh`).

| Probe | Result |
| --- | --- |
| Auth / project registration | OK |
| Production Elm compile + config | OK |
| esbuild of `frontend.js` | Succeeds (~183–200 kB, "Done in 29–45ms") |
| Host packaging gate | **Fails** with "package the Frontend JS" despite successful esbuild output |

Probes that still failed at the same gate:

- Restored `elm-pkg-js-includes.js` + starter port JS
- Minimal `Website.view` (no brochure markup)
- No `elm-pkg-js` surface + slim no-ports `Frontend.elm`
- Tiny `public/` (no webp assets)
- Branch preview and `main` first deploy

Conclusion: **host-side packaging false failure** on first deploy for this app. Not fixed by app content. `https://synthesis-frame.sjalq.app/` remains the Lamdera first-deploy placeholder (version 0). Manus URL unchanged: `https://synthframe-yjaxu4tj.manus.space/`.

Failed run examples: `2026-12-29T09-44-18-035Z` (e37e827), `2026-12-29T09-52-24-456Z` (39f8852), `2026-12-29T09-53-32-632Z` (tiny public).

### Interim owned live brochure (static)

Because the brochure is static HTML/CSS/assets, an owned interim URL is published via PortLink (static path, no process):

- **Live:** https://links.sjalq.app/t/D5lMSBjThbA2/
- **Source dir:** `public-live/` (relative asset paths for `/t/{slug}/` hosting)
- Editable source remains `website/`; rebuild with `python3 scripts/node/build-website.py` then refresh `public-live/` from `public/site.html` + assets (rewrite root-absolute asset hrefs to relative).
- PortLink slot freed by revoking obsolete "16 Dec SOD prep" link only.
- Verified 2026-12-29: HTML 200, `styles.css` 200, six webp assets reachable, no Manus scripts/forms.

### Public Frontend simplification retained

`src/Frontend.elm` is brochure-only (Website.view, native navigation, no ports/subscriptions/backend messages). Starter port JS removed from the active tree; reference copy remains under `records/starter-reference/`.

### Still required for canonical `synthesis-frame.sjalq.app`

Platform/host fix or support for the packaging gate (esbuild success treated as failure). After host fix: `bash scripts/deploy-website.sh` from main, then verify root + assets + desktop/mobile; keep PortLink as fallback until confirmed.
