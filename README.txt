Frontline Suite — Unified Live & ComicFury Snapshot (v67, 2026-12-25)
======================================================================

This single archive keeps ComicFury's exact layout/ + apps/ structure as your
single source of truth for all three workflows:

1. LOCAL TESTING (No rebuild needed)
------------------------------------
Windows: Double-click launch-frontline.bat (opens http://localhost:8080).
Or open a terminal inside this folder and run:
  python3 dev_server.py
Then open http://localhost:8080 in your browser.
Edit any file in layout/ or apps/ and refresh the browser — changes appear live!

2. LIVE STATIC HOSTING (Netlify, Cloudflare Pages, GitHub Pages, Neocities)
---------------------------------------------------------------------------
The pre-built static site is already in dist/ (ready to drag-and-drop onto
Netlify Drop, Cloudflare Pages, or GitHub Pages).
Whenever you edit files in layout/ or apps/, double-click build-dist.bat
(or run: python3 build.py) to regenerate dist/.

3. COMICFURY DEPLOYMENT
-----------------------
Use ComicFuryUploader-v11 (recommended) or paste these source-of-truth files
directly into ComicFury:
  - layout/comicfury-overall-layout-v61.txt  -> Edit Layout -> HTML
  - layout/comicfury-layout-css-v10.txt       -> Edit Layout -> CSS
  - apps/*.txt                               -> Manage Pages -> Source mode

Version Highlights (v67, 2026-12-25)
------------------------------------
  - Overall Layout v57 & Layout CSS v9: Notification Bell + Quiet Mode (with 1h
    timer), Browser/OS Notifications + optional ntfy push, Device Sync (#flsync=),
    12-word Recovery Kit, Easy-Tap / High Contrast / Reduced Motion, and
    mobile-friendly double-tap Gatekeeper auto-lock dot (?lock=1)
  - Frontline Social v118: Seamless Live Circle friend DMs, Portable Passport,
    Limited Invites, Auto Flood Shield, Moderation, and offline QR sharing
  - Frontline Messenger v19, Moments v7 (custom emoji reactions), Channels v12
  - Frontline Journal & Polls v9: Sequestered per-author drafts, Open to whole
    system opt-in, tag pills, pinning, prompt starters, and Yes/No/Abstain polls
  - Frontline Gatekeeper v4 (?lock=1 auto-lock), Help v3, Self-Host v3
  - All 28 Frontline app pages
