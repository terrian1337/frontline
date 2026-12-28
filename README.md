# Frontline

Frontline is a free, local-first web and Android suite for daily organization, grounding, and private encrypted peer circles. Everything runs in your browser or on your phone with no central account database, no sign-up forms, and no analytics tracking.

## What Is Included

Frontline opens in **Everyday Mode** by default, focusing on practical tools for daily life, studying, and bad memory days:

- **Frontline Social & Messenger:** Encrypted peer circles, 1-on-1 and group DMs, topic channels, and 24-hour check-ins.
- **Routines & Nightstand:** Resettable daily checklists, a "Where Things Live" tracker, and a dim wind-down space for late nights.
- **Grounding & Care Card:** 5-4-3-2-1 sensory grounding, guided breathing, and shareable communication cards for when talking feels hard.
- **Handoff, Session Prep & Patterns:** Medication logs, appointment prep notes, and personal trend tracking.
- **Exporter & Device Sync:** Full portable JSON backups, 12-word Recovery Phrases, and QR-code device pairing.
- **Optional Plural / System Mode:** Fronting Board, Headspace, System Agreements, Sequestered Journal, and PluralKit token sync stay hidden unless you turn them on.

## Privacy & Android Permissions

Frontline is built as a static HTML/JS bundle so anyone can inspect the code directly:

- **Local storage only:** Your notes, routines, and keys stay in `localStorage` and `IndexedDB` on your device.
- **Client-side encryption:** Live circles, DMs, and device sync messages are encrypted on your device with `AES-256-GCM` before touching a relay.
- **Android APK permissions:**
  - `INTERNET` & `ACCESS_NETWORK_STATE`: Used only when you connect to a live `wss://` relay for circles, DMs, or sync. Offline tools work with zero signal.
  - `RECORD_AUDIO`, `CAMERA` & `MODIFY_AUDIO_SETTINGS`: Used only if you start a peer-to-peer voice/video call or attach media in Messenger.

## Building & Self-Hosting

Frontline is a pure static site built with Python 3:

```bash
python3 build.py
```

This outputs the complete 31-page static site into `dist/`, which you can host on any static web host or wrap into an Android APK using `capacitor.config.json` and `.github/workflows/build-android-apk.yml`. See `README-ANDROID.md` for APK signing instructions.
