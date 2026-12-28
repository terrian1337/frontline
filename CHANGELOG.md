## [v150] — 2026-12-27
### Added
- **Site-Wide Beta Notice in Footer (`layout/comicfury-overall-layout-v84.txt`):**
  - Added an explicit **Beta** badge and status note to `#fl-site-footer` across all pages with a direct link to the Bug Reporter (`/FrontlineFeedback/`).

---

## [v149] — 2026-12-27
### Added
- **One-Click Primary Social Circle Access (`apps/frontline-social-comicfury-v140.txt`):**
  - Added a **Join Primary Social Circle** button directly on the main **Frontline Social** Feed (`#fl-next-steps-banner`) and a dedicated **Primary Frontline Social Circle** card inside **Circles & Invites** (`#panel-sync`), allowing anyone to join `#live=X0w-zK7b97UnzUre8KTqYYupwKNzYRTi` in one click.
  - Buttons automatically hide or switch to **Open Primary Circle** once the user has joined.

---

## [v148] — 2026-12-27
### Changed
- **ComicFury Extra Files & OG Image Paths (`files/og-*.png`, `layout/comicfury-overall-layout-v83.txt`, `render_site.py`, `build.py`):**
  - Moved all 8 Waxley 1200×630 link-preview banners (`og-*.png`) into `files/` so `ComicFuryUploader` automatically uploads them to ComicFury Extra Files.
  - Pointed `og:image` and `twitter:image` in Overall Layout `v83` and `render_site.py` to `/files/og-preview.png` (and per-page `/files/og-*.png` in `dist/`).

---

## [v147] — 2026-12-27
### Added
- **Per-Page Waxley Link-Preview Banners (`favicons/og-*.png`, `pages.json`, `render_site.py`):**
  - Generated 1200×630 Waxley link-preview banners for **Why Frontline** (`og-why-frontline.png`), **About Us** (`og-about.png`), **Grounding** (`og-grounding.png`), **Nightstand** (`og-nightstand.png`), **Routines** (`og-routines.png`), **Messenger** (`og-messenger.png`), and **Help** (`og-help.png`), alongside the default `og-preview.png`.
  - Updated `render_site.py` and `pages.json` so static `dist/` builds inject page-specific `og:image`, `og:description`, `og:url`, and `twitter:*` meta tags while keeping ComicFury `Overall Layout` valid for all Extra Pages.

---

## v145 (2026-12-27)
- **About Us Page (`apps/frontline-about-comicfury-v1.txt`, `apps/why-frontline-comicfury-v9.txt`, `layout/comicfury-overall-layout-v81.txt`):**
  - Added `/FrontlineAbout/` introducing Tessa Esquibel (RobotGirlfriend), the two-year evolution from plain-text anxiety prototypes to a peer-to-peer multi-page architecture connected to a core hub, and the commitment to staying free of corporate buyouts and data harvesting.
  - Linked `/FrontlineAbout/` in the Why Frontline footer and wired `/frontlineabout` into Overall Layout `v81` (`safeAlways`, `classifyEntry` under Admin/Backup/Info, and `hasOwnBanner`).

## v144 (2026-12-27)
- **Why Frontline — Primary Frontline Social Circle Invite (`apps/why-frontline-comicfury-v8.txt`):**
  - Added a direct invitation to the primary **Frontline Social Circle** (`https://frontline.cfw.me/FrontlineSocial/#live=X0w-zK7b97UnzUre8KTqYYupwKNzYRTi`) in both the header action bar (`#btn-why-join-circle-top`) and a dedicated invite section (`#why-social-circle`, `#btn-why-join-circle`).

## v142-patched (2026-12-27)
- **Frontline Messenger — Pin & Organize Chats and Friends (`apps/frontline-messenger-comicfury-v30.txt`, `layout/comicfury-overall-layout-v79.txt`):**
  - **Pin Conversations:** Added one-tap **Pin / Unpin** buttons directly on every thread row in Conversations and in the active chat header (`#btn-msg-pin-thread`). Pinned threads always stay anchored at the top under a `📌 Pinned` section so important conversations never get buried by new activity.
  - **Conversation Folders & Filters:** Added a filter pill bar (`All`, `📌 Pinned`, `Unread`, plus custom folders) and a **Folder** organizer modal (`#msg-folder-modal`) to group chats into custom folders (e.g., *Close Friends*, *Care Team*, *Study*).
  - **Pin Friends & Circle Peers:** Added a **★ Pin** toggle on every row in the **People** drawer (`Friends` and `Circle Peers`), keeping pinned contacts at the top of the list.
  - **Cross-Device Sync:** Synced pinned threads, custom folders, and pinned peers across Passport and Device Sync (and prioritized pinned threads before the 80-thread sync cap in Overall Layout `v79`).

## v90 (2026-12-26)
- **Fix `loadState()` TDZ ReferenceError in Frontline Social (`apps/frontline-social-comicfury-v124.txt`):**
  - Moved `DEMO_FRIEND_HANDLES` and `DEMO_POST_IDS` declarations above `let state = loadState();` so `scrubDemoLeaksFromState()` never throws `ReferenceError: can't access lexical declaration 'DEMO_FRIEND_HANDLES' before initialization` during initial page load.

## v88 (2026-12-26)
- **True Offline / Self-Host CSS Resilience (`comicfury-overall-layout-v70.txt`, `littles-safe-corner-comicfury-v8.txt`):**
  - Embedded a compiled, zero-network offline Tailwind fallback stylesheet (`#fl-offline-tw`, `media="not all"` by default) that automatically activates whenever `cdn.tailwindcss.com` is unreachable (offline `localhost`, USB drive, or strict firewall), without affecting online rendering.
  - Guarded `tailwind.config` assignments in Overall Layout and Little's Safe Corner with `if (typeof tailwind !== "undefined")` so offline loads never throw `ReferenceError`.

## v86 (2026-12-26)
- **Restore Gear Icon on Settings / Setup Buttons:**
  - Restored the crisp SVG gear icon on `#btn-toggle-settings` across **Journal & Polls** (`v10`), **Session Prep** (`v7`), **Routines** (`v7`), **Nightstand** (`v6`), **Agreements** (`v5`), **Patterns** (`v6`), and **Handoff & Meds** (`v8`)—fixing the blank Settings button on mobile screens—plus `#btn-open-grownup` in **Little's Safe Corner** (`v7`).

## v85 (2026-12-26)
- **Replace Bubble Wrap with Sensory Bead Track in Little's Safe Corner (`apps/littles-safe-corner-comicfury-v6.txt`):**
  - Replaced Endless Bubble Wrap (which overlapped with Rainbow Silicone Pop-It) with a **Sensory Bead Track** featuring 4 horizontal pastel bead rails where tapping any bead slides it and adjacent beads smoothly across the bar with a soft wooden click.

## v84 (2026-12-26)
- **Little's Safe Corner — Cozy Fidget Box (`apps/littles-safe-corner-comicfury-v5.txt`):**
  - Added a new **Fidgets** tab (`#tab-fidgets`) alongside Safe Space, Doodle Pad, and Bubbles.
  - Includes 6 gentle, offline, sensory-friendly fidget toys: **Endless Bubble Wrap** (poppable 30-bubble sheet + counter + Fresh Sheet reset), **Rainbow Silicone Pop-It** (5×5 dimples + Flip Board), **Cozy Fidget Spinner** (tap/spin with gentle coast-down & Reduced Motion support), **Clicky Fidget Cube** (Rocker Switch, Squishy Boop Button, Color Dial, Smooth Slider), **Smooth Worry Stone** (press/hold with grounding phrases), and **Starry Calm Jar** (swirlable floating sparkles).
  - Includes a **Soft Sound: On/Off** toggle using gentle Web Audio API tones and optional subtle mobile haptics.

## v82 (2026-12-26)
- **Fix Demo Mode Avatars & Sender Names in Messenger & Channels (`frontline-messenger-comicfury-v23.txt`, `frontline-channels-comicfury-v14.txt`):**
  - Updated `buildDemoState()` messages in both **Frontline Messenger** and **Frontline Channels** to use `authorName`, `authorHandle`, `accent`, and `clientId` (matching regular live messages) so avatars show proper initials instead of `?` and Jordan's own demo messages align on the right.
  - Added defensive `m.authorName || m.senderName || m.authorHandle || 'Member'` fallbacks in message rendering, previews, and replies.

## v81 (2026-12-26)
- **Demo Mode Isolation & Active Profile Leak Fix (`apps/frontline-social-comicfury-v122.txt`):**
  - Prevented `publishAccountSync()`, `scheduleSeenAccountSync()`, and `publishPresence()` from firing while in Demo Mode, and disconnected live/account sync sockets on entering Demo Mode (reconnecting on exit) so `Jordan (@jordan-demo)` can never overwrite your real account or sync to other devices.
  - Added automatic scrubbing in `loadState()` and `mergeAccountSyncSnapshot()` to remove any previously leaked `jordan-demo` profile or demo circle/friend data and restore your real `activeProfileId` (including in Everyday / Singlet mode where no profile switcher is shown).
  - Restored `syncEverydayModeUI()`, `renderFronterStrip()`, `renderNotifications()`, and `#header-author-select` state cleanly when exiting Demo Mode; bumped `FL_SOCIAL_APP_VERSION` to `122`.

## v80 (2026-12-25)
- **Unified Global Demo Mode Across All Social Apps:**
  - Added `window.FrontlineDemoMode` (`frontline_demo_mode_v1`) in `comicfury-overall-layout-v67.txt` (with a **Social Demo Mode** toggle in **Settings → General**, automatic `?demo=1` / `#demo` activation, and Device Sync publish protection while Demo Mode is active; bumped `FL_LAYOUT_VERSION` to `67`).
  - Added full interactive Demo Modes to **Frontline Messenger** (`v22`), **Frontline Moments** (`v8`), **Frontline Channels** (`v13`), and **Frontline Public Profiles** (`v16`), all sharing the same dummy cast (**Jordan**, **Alex Rivera**, **Sam Chen**, **Maya Patel**, **Devon Brooks**) and feature-explaining sample content.
  - Toggling Demo Mode in any Social app, in **Settings → General**, or across tabs toggles **all 5 Social apps together**, with a **Start Setup / Onboarding →** link straight into `FrontlineSocial/?onboarding=1`.

## v79 (2026-12-25)
- **Complete Interactive Demo Mode (`apps/frontline-social-comicfury-v120.txt`):**
  - Demo Mode now boots into a self-contained dummy account (`@jordan-demo`), dummy circle (`Campus & Friends (Demo Circle)`), and 4 non-existent friends (`@alex-demo`, `@sam-demo`, `@maya-demo`, `@devon-demo`) without touching saved `localStorage` or connecting to live MQTT relays.
  - Populated with 5 feature-explainer posts and threaded comments covering Zero-Server Privacy, Everyday vs. Plural Mode, Live Circles, Messenger & Calls, Routines/Nightstand/Handoff/Session Prep, Grounding/Care Card/Quick Exit/Gatekeeper, and PluralKit/Recovery/Exporter.
  - Supports `?demo=1` or `#demo` URLs to skip onboarding straight into Demo Mode, a **"Try Interactive Demo First"** button inside onboarding, and a **"Start Setup / Onboarding →"** button in the Demo Mode banner.

## v78 (2026-12-25)
- **Frontline Social Friend Request Replay, Dismiss & Block (`apps/frontline-social-comicfury-v119.txt`):**
  - **Circle-Sync Replay:** Pending outgoing friend requests (up to 30 days) and recent acceptances/declines (up to 14 days) now replay automatically during circle `sync_request` handshakes (with a 30s per-circle cooldown) and broadcast to matching joined circles.
  - **Silent Dismiss:** Incoming friend requests now include a **Dismiss** button that hides the request permanently (`resolvedFriendRequests`) without sending a decline notice.
  - **Block Option:** Incoming friend requests now include a **Block** button that permanently ignores future requests from that user, hides their posts from your feed, and can be managed/unblocked in **Friends Directory → Blocked Users**. Synced across devices via Account & Device Sync.
  - Bumped `FL_SOCIAL_APP_VERSION` to `119`.

## v77 (2026-12-25)
- **Two-Tier Sync: All Social by Default, Everything Else with Permission (`comicfury-overall-layout-v66.txt`):**
  - Removed `frontline_social_state_`, `frontline_social_account_id_`, `frontline_messenger_state_`, `frontline_moments_state_`, and `frontline_channels_state_` from `EXCLUDED_PREFIXES` so **all Social data** (profiles, friends, Live Circles, Messenger DMs, Moments, Channels, Public Profiles & Notifications) syncs **by default** whenever Device Sync is active.
  - Added smart thread/message merging for `frontline_messenger_state_` in Device Sync so threads created on different devices merge without overwriting each other.
  - Moved **Personal, Wellness & System Tools** (Journal, Polls, Handoff & Meds, Session Prep, Routines, Nightstand, Agreements, Headspace, Patterns, Care Card, Quiet/Safe Corners, Fronting Board, PluralKit tokens/pins, Theme, Accessibility & Menu Layout) behind an explicit opt-in permission toggle (`frontline_device_sync_personal_v1`) in **Settings → Device Sync**.
  - Bumped `FL_LAYOUT_VERSION` to `66`.
- **Frontline Messenger (`apps/frontline-messenger-comicfury-v21.txt`):**
  - Messenger now replies directly to `acct_req` broadcasts and listens for `fl:device-sync-applied` so new conversations sync to mobile immediately without needing Frontline Social open on PC.

## v76 (2026-12-25)
- **Frontline Messenger (`apps/frontline-messenger-comicfury-v20.txt`):**
  - Replaced the cluttered wrapped chip cloud under Conversations with a collapsible **People** section (`btn-msg-people-toggle`, persisted in `frontline_msg_people_open_v1`).
  - Separated **Friends** and **Circle Peers** into dedicated tabs (defaulting to **Friends**) with a live **Filter people...** search box.
  - Replaced truncated chips with scannable rows showing display name, `@handle`/circle name, Singlet Lock indicator (`🔒`), and an **Open** / **DM** action badge.

## v74 (2026-12-25)
- **Mobile Menu & Settings Tray Fix (`comicfury-layout-css-v11.txt`, `comicfury-overall-layout-v64.txt`):** Pinned `#fl-nav-safety-tray` (`Settings & Sync`, `Breather`, `Quick Exit`) with `flex-shrink: 0` and `env(safe-area-inset-bottom)`, sized `#fl-nav-drawer` to `100dvh` with `min-height: 0` on `.fl-nav-links` so the scrollable tool grid never pushes Settings off-screen on mobile, and added `max-h-[90dvh]` + scrollable tab bar to `#fl-settings-modal`.

## v73 (2026-12-25)
- **Overall Layout v63 (`comicfury-overall-layout-v63.txt`):**
  - Fixed two startup `ReferenceError` bugs in the Universal Settings / Device Sync script (`dsQrBtn` undeclared in outer scope and `isMasked` referenced inside `updateBackupReminderUI`) that prevented Device Sync and Account Recovery from initializing on page load and left the drawer badge stuck on `Sync: Off`.
  - Bumped `FL_LAYOUT_VERSION` to `63` so paired devices automatically prompt to refresh.

# Frontline Suite — Evolving Changelog

All notable changes to the **Frontline** live-site snapshot (`layout/` + `apps/` + `dist/`) are documented in this file.  
Newest versions appear at the top. When making future changes, add a new `## [v71-clean] — 2026-12-25
### Fixed & Improved
- **Automatic Layout Version Reload Banner (`layout/comicfury-overall-layout-v61.txt`):**
  - Device Sync now broadcasts `layoutVersion: 61` in `dev_snap`, `dev_delta`, and `dev_req` payloads so any future layout update automatically pops a sticky **Refresh** notice on paired devices running an older cached layout.
- **Frontline Social Version Bump (`apps/frontline-social-comicfury-v118.txt`):**
  - Bumped `FL_SOCIAL_APP_VERSION` from `109` to `118` so older cached Frontline Social tabs immediately show the refresh banner to stay in sync.

---

## [v146] — 2026-12-27
### Added
- **Link Preview Embeds & Social Banner (`layout/comicfury-overall-layout-v82.txt`, `favicons/og-preview.png`):**
  - Added Open Graph (`og:type`, `og:site_name`, `og:title`, `og:description`, `og:image`, `og:image:width`, `og:image:height`), Twitter/X `summary_large_image`, `description`, and `theme-color` meta tags to `<head>` using `[v:pagetitle] - [v:webcomicname]` so every Frontline route generates a clean rich link preview.
  - Added a 1200x630 Waxley + Frontline preview banner (`favicons/og-preview.png`, copied to `dist/og-preview.png` on build).

---

## [v72-clean] — 2026-12-25
### Fixed
- **Overall Layout (`layout/comicfury-overall-layout-v62.txt`):**
  - **Retained Snapshot Flush for Device Sync:** `publishDelta()` now schedules a retained `/snap` update 2.5 seconds after any delta (and flushes immediately when hiding/leaving a tab), ensuring phones or second browsers that open later always receive menu pins, folder rollups, and settings changes even if the first tab isn't open at that moment.
  - **Wake-Up Re-Sync:** Returning to a backgrounded tab or waking a phone now automatically sends a `dev_req` to pull any missed updates.
  - Bumped `FL_LAYOUT_VERSION` to `62`.

---

## [v70-clean] — 2026-12-25
### Added & Changed
- **Device Sync Expansion (`layout/comicfury-overall-layout-v60.txt`):**
  - Added **Pinned Favorites** (`frontline_nav_pins_v1`), **Folder Rollups** (`frontline_nav_groups_v3`), **Easy-Tap Targets** (`frontline_easy_tap_v1`), **High Contrast** (`frontline_high_contrast_v1`), **Support Focus Areas** (`frontline_support_focus_v1`), **Beta Tools** (`frontline_beta_tools_enabled_v1`), **Notification Scope Filter** (`fl_nav_notif_scope_v1`), and **Dismissed Alerts** (`fl_nav_dismissed_reqs_v1`) to `EXACT_SYNC_KEYS` and `SILENT_SYNC_KEYS`.
  - Added live UI refresh handlers (`fl:device-sync-applied`) so pinned tools, folder collapse states, accessibility modes, notification scope, and beta visibility update immediately across paired devices without page reloads.

---

## [v69-clean] — 2026-12-25
### Changed
- **Navigation Drawer Redesign (`layout/comicfury-overall-layout-v59.txt`, `layout/comicfury-layout-css-v10.txt`):**
  - **2-Column Compact Icon Grid:** Converted category tool lists inside the left Menu drawer into compact 2-column icon tiles with clean short labels and top-right unread badges.
  - **Pinned Favorites & Recent Strip:** Added 1-tap `★` pinning on every tool tile (up to 6 pinned favorites, stored in `frontline_nav_pins_v1`) plus a **Recent** quick-jump strip (`frontline_nav_recent_v1`) at the top of the drawer (both strictly filtered by Gatekeeper and Everyday/Plural mode).
  - **Separated Admin, Backup & Info:** Moved infrequent setup/admin/info pages (*Exporter*, *Self-Host*, *Server Peer*, *Stash*, *Help*, *Feedback & Bugs*, *Privacy & Legal*) into a dedicated dashed **Admin, Backup & Info** section at the bottom of the drawer so daily tools stay front and center.

---

## [v68-clean] — 2026-12-25
### Added & Changed
- **Frontline Garden (`apps/frontline-garden-comicfury-v1.txt`, `/FrontlineGarden/`):**
  - Added a private visual sanctuary for calming and happy-inducing images stored locally in `IndexedDB` (`frontline_garden_media_v1`) with client-side resizing/compression, drag-and-drop, and clipboard paste (`Ctrl+V`) support.
  - Supports **Shared Garden** vs. **Private / Sequestered** images (locked to the fronting alter and automatically hidden when Gatekeeper is active), **Happy Shuffle**, mood filtering, pinning, and a distraction-free **Sanctuary Lightbox** with **Soft Dim** and **Slideshow** modes.
  - Links directly to `/FrontlineExporter/?app=garden` for backups and restore.
- **Suite Integration (`layout/comicfury-overall-layout-v58.txt`, `apps/frontline-gatekeeper-comicfury-v5.txt`, `apps/frontline-exporter-comicfury-v21.txt`, `apps/frontline-help-comicfury-v4.txt`):**
  - Added **Garden** to the Care navigation drawer group, Gatekeeper's **Allowed Pages** list (hidden by default when locked), **Frontline Exporter** (`?app=garden` support, excluded from the default Master Bundle so routine text backups stay small), and **Frontline Help**.

---

## [v67-clean] — 2026-12-25
### Added & Changed
- **Frontline Help (`apps/frontline-help-comicfury-v3.txt`):**
  - Updated all user-facing documentation to match `v67`, covering **Messenger** (seamless Circle friend DMs & P2P calls), **Channels**, **Moments** (custom emoji reactions), **Notification Bell**, **Browser/OS Alerts**, **`ntfy` push**, **1-tap Quiet Mode (1h timer)**, **Device Sync (`#flsync=`)**, **12-word Recovery Kit**, **QR Sharing**, **Journal & Polls QoL**, **Gatekeeper `?lock=1` double-tap auto-lock**, and **Beta Tools**.
- **Self-Host & Download (`apps/frontline-self-host-comicfury-v3.txt`):**
  - Wired `DOWNLOAD_ZIP_URL` to the updated Dropbox `FrontlineLiveSiteSnapshot-latest.zip` direct-download link (`dl=1`).
- **`README.txt`:**
  - Updated version highlights and layout/app file references to `v67`.

---

## [v63-clean] — 2026-12-25
### Added & Changed
- **Frontline Journal & Polls (`apps/frontline-journal-comicfury-v9.txt`):**
  - **Per-Author Sequestered Drafts (`fl_jrn_drafts_v1`):** Auto-saves unsaved composer drafts locally per author, restores only when that author is actively fronting and Gatekeeper is unlocked, and clears composer inputs immediately on switch-out.
  - **Open to Whole System (`systemWide`) Opt-In:** Added an off-by-default toggle for shared system notes readable by any fronting alter (still locks automatically under Gatekeeper) with a clear `Shared with whole system` badge.
  - **Writing & Browsing QoL:** Added live character counters (`0 / 100` and `0 / 5000`), prompt starters (*Brain Dump*, *Grounding Check-In*, *Therapy Note*, *Gratitude*), Pin/Unpin sorting, Expand/Collapse All, **Unlocked Only** filter, Date Range & Sort controls, clickable `#tag` pills & autocomplete derived strictly from unlocked entries, and 1-click Copy for single entries or unlocked summaries.
  - **Polls QoL:** Added a 1-click **Yes / No / Abstain** preset, **Open / Closed** status filter, and 1-click **Copy** for poll results.

---

## [v66-clean] — 2026-12-25
### Added
- **Notification Bell Quiet Mode (`layout/comicfury-overall-layout-v57.txt`, `apps/frontline-social-comicfury-v117.txt`):**
  - Added a 1-tap **Quiet / Muted** toggle directly in the Notification Bell popover header, plus a quick **1h** timer pill and **Unmute** button when active.
  - When Quiet Mode is on, Browser/OS Notifications, optional `ntfy` mobile pings, and the red unread bell badge are paused without losing or unchecking your saved notification categories.
  - Added a matching **Quiet Mode (Mute All Live Alerts)** toggle in **Universal Settings → Notification Preferences** and included `quietMode` / `quietUntil` in **Device Sync** and **Portable Passport** sync.

---

## [v65-clean] — 2026-12-25
### Changed
- **Shared Overall Layout (`layout/comicfury-overall-layout-v56.txt`):**
  - Double-tapping the drawer's quick-Gatekeeper dot now navigates to `/FrontlineGatekeeper/?lock=1` when unlocked (or `/FrontlineGatekeeper/` when already locked so you can reach the unlock screen).
- **Frontline Gatekeeper (`apps/frontline-gatekeeper-comicfury-v4.txt`):**
  - Added `?lock=1` auto-lock handling: immediately hides the unlocked view, strips `?lock=1` from the URL, vaults PluralKit tokens, locks Gatekeeper, and redirects straight to your configured `redirectTarget` without duplicating vaulting logic across other pages.

---

## [vXX-clean]` section above the previous release.

---

## [v62-clean] — 2026-12-25
### Added
- **Browser / OS Notifications & Optional ntfy Push (`layout/comicfury-overall-layout-v54.txt`):**
  - Added opt-in **Browser / OS Notifications** (using the Web Notification API with permission status badge, **Only when tab is in background** toggle, and a **Test** button) inside **Universal Settings → Notification Preferences**.
  - Added optional **ntfy Topic URL** support for mobile / closed-tab alerts (sends only a generic category ping with no message text or handles).
  - Automatic seeding on page load so existing unread items don't spam alerts; only newly arriving unread items (respecting category toggles and Gatekeeper lock) trigger OS/ntfy alerts.
- **Automatic Sync for Notification Settings (`layout/comicfury-overall-layout-v54.txt`, `apps/frontline-social-comicfury-v116.txt`):**
  - Notification preferences (`frontline_notif_prefs_v1`) now sync silently when **Device Sync** is enabled and also sync via **Portable Passport** (`acct_snap`), updating the Settings UI live.

---

## [v49-clean] — 2026-12-25
### Changed
- **Clean Public Snapshot Separation:** Moved `deploy_comicfury.py` and `deploy-comicfury.bat` out of the main Frontline user snapshot into a standalone maintainer archive (`ComicFuryUploader.zip`), so end-users downloading Frontline don't see maintainer upload scripts or deploy state files.

---

## [v48-clean] — 2026-12-25
### Added
- **ComicFury Bulk Uploader (`deploy_comicfury.py` & `deploy-comicfury.bat`):**
  - Added a local Playwright Firefox uploader that reads `pages.json`, opens a visible browser window for manual login (no credentials stored), switches ComicFury's CKEditor to **Source** mode so scripts/styles are preserved, and updates matching Extra Pages automatically.
  - Tracks SHA-256 hashes in `.comicfury-deployed.json` so subsequent runs only upload changed files, with `--dry-run`, `--all`, `--only`, and `--mark-synced` modes.

---

## [v47-clean] — 2026-12-25
### Added
- **`CHANGELOG.md`:** Added this evolving changelog to the root of the Frontline snapshot to track per-version changes across `layout/`, `apps/`, and launcher/build scripts.

---

## [v46-clean] — 2026-12-25
### Changed
- **Frontline Social (`apps/frontline-social-comicfury-v110.txt`):**
  - Expanded the **Welcome to Frontline** onboarding modal beyond a binary Plural/Individual prompt to include optional multi-select **Support Focus Areas** (`Executive Function & Memory`, `Sensory & Non-Speaking`, `Grounding, Trauma & Panic`, `Sleep, Mood & Med Pacing`, and `Physical Accessibility, Mobility & Chronic Pain`).
  - Added quick **Display & Input Accessibility** toggles (**Easy-Tap**, **High Contrast**, and **Reduced Motion**) directly inside the Welcome screen.
  - Added personalized **"Your Tools"** quick links in the post-onboarding Next Steps banner based on selected focus areas, improving privacy by not assuming a single reason for using the suite.

---

## [v45-clean] — 2026-12-25
### Removed
- **Bunny's Corner (`apps/bunnys-corner-comicfury-v9.txt`):**
  - Removed the redundant **Shutdown Mode** button from the top header (`shutdownActive` and its click handler) to keep the header focused on **Voice**, **Dim**, and **Beacon**.

---

## [v44-clean] — 2026-12-25
### Added
- **Bunny's Corner (`apps/bunnys-corner-comicfury-v8.txt`):**
  - Added Settings editors (`bunnys_corner_sensory_config_v1`) to rename the 5 bottom sensory dock buttons, customize the **Quiet / No Talking** banner title/guidance/message, and add or remove **Safe Textures** chips and **Rest / Mobility Aid** buttons, plus a **Reset Defaults** action.
- **Frontline Patterns (`apps/frontline-patterns-comicfury-v4.txt`):**
  - Added Settings controls to add custom Quick Pattern Check-In states and hide or restore default states.
- **Frontline Session Prep (`apps/frontline-session-prep-comicfury-v5.txt`):**
  - Added Settings controls to add custom Session & Accessibility accommodation checkboxes and hide or restore default ones.

---

## [v43-clean] — 2026-12-25
### Added
- **Bunny's Corner (`apps/bunnys-corner-comicfury-v7.txt`):**
  - Wired live in-app actions for the remaining sensory dock buttons:
    - **Quiet / No Talking:** Switches Mood Light to *Overwhelmed / Need Quiet* and displays a Quiet banner on Quick Talk with a 1-tap **+ Add to Message** button.
    - **Safe Textures:** Opens a **Safe Textures & Comfort Items** panel with 1-tap message chips and auto-pulls matching items/locations from **Frontline Routines** (*Where Things Live*).
    - **Rest / Mobility Aid:** Acquires a **Screen Wake Lock** (`navigator.wakeLock`), enables **Easy-Tap** (`fl-easy-tap`) larger touch targets, and opens a **Rest & Mobility Support** card with 1-tap care request buttons.

---

## [v42-clean] — 2026-12-25
### Changed
- **Bunny's Corner (`apps/bunnys-corner-comicfury-v6.txt`):**
  - Moved the 5 Sensory Needs toggles into a persistent, centered bottom dock (`fixed inset-x-0 bottom-0`) with balanced `min-h-[44px]` touch targets and raised toast clearance.
  - Wired **Lights Low** directly to **Extra-Dim Screen**, **Text / Tap Only** directly to **Tap-to-Talk Voice** mute, and rendered active sensory needs as pill badges on the **Full-Screen Beacon**.

---

## [v41-clean] — 2026-12-25
### Added
- **Frontline Routines (`apps/frontline-routines-comicfury-v4.txt`):**
  - Added **Effort / Energy Cost** (`low` / `medium` / `high`) tags so low-effort routines stay visible in **Low Battery** mode, plus an optional **Focus / Body-Double Countdown Timer** (`timerMins`) per routine.
- **Handoff & Meds (`apps/frontline-handoff-comicfury-v6.txt`):**
  - Added **Smallest Next 2-Minute Step** (`nextStep`) inside *What We Were Just Doing* and medication **Refill Tracking** (`pillsRemaining`, `refillAlertAt`) with automatic dose decrement/undo and low-refill alerts.
- **Bunny's Corner (`apps/bunnys-corner-comicfury-v5.txt`):**
  - Added **1-Tap Shutdown Mode** (later removed in `v45-clean`) and the 5-button **Sensory Needs** bar (`bunnys_corner_sensory_profile_v1`).
- **Frontline Grounding (`apps/frontline-grounding-comicfury-v5.txt`):**
  - Added state-tagged coping logs (*Anxiety / Panic*, *Sensory Overload*, *Dissociation / Blurry*, *Physical Pain / Flare*) via `frontline_grounding_helped_states_v1`.
- **Frontline Patterns (`apps/frontline-patterns-comicfury-v3.txt`):**
  - Added **ADHD Paralysis**, **Panic Spike**, **Autistic Burnout**, and **PEM / Physical Flare** Quick Pattern Check-In states.
- **Frontline Session Prep (`apps/frontline-session-prep-comicfury-v4.txt`):**
  - Added **Session & Accessibility Accommodations** checkboxes compiled into the **1-Click Appointment Brief**.

---

## [v40-clean] — 2026-12-25
### Added
- **Global Accessibility & 5th Support Focus (`layout/comicfury-overall-layout-v50.txt`, `layout/comicfury-layout-css-v8.txt`):**
  - Added global **Easy-Tap Targets** (`frontline_easy_tap_v1`) and **High Contrast** (`frontline_high_contrast_v1`) toggles with pre-paint initialization and Device Sync support.
  - Added the 5th Support Focus area: **Physical Accessibility, Mobility & Chronic Pain** (`physical` in `frontline_support_focus_v1`).
- **Frontline Social (`apps/frontline-social-comicfury-v109.txt`) & Frontline Exporter (`apps/frontline-exporter-comicfury-v19.txt`):**
  - Wired `physical` into Passport sync and Master Bundle exports alongside the new accessibility keys.

---

## [v39-clean] — 2026-12-25
### Added
- **Support Focus Areas (`layout/comicfury-overall-layout-v49.txt`):**
  - Introduced the opt-in **Support Focus Areas** (`frontline_support_focus_v1`) in Settings & Sync (*Executive Function & Memory*, *Sensory & Non-Speaking*, *Grounding, Trauma & Panic*, *Sleep, Mood & Med Pacing*).
- **Frontline Social (`apps/frontline-social-comicfury-v108.txt`) & Frontline Exporter (`apps/frontline-exporter-comicfury-v18.txt`):**
  - Synced `frontline_support_focus_v1` across Passport-linked devices and included it in Master Bundle exports.

---

## [v38-clean] — 2026-12-24
### Baseline
- Unified ComicFury-native Frontline snapshot (`layout/`, `apps/`, `dist/`, `pages.json`, `build.py`, `render_site.py`, `dev_server.py`, `launch-frontline.bat`, `launch-stash.bat`, `build-dist.bat`).
