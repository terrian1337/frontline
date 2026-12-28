# Frontline

**Local-first, zero-account wellness tools and encrypted peer circles** — in your browser or as an offline-first Android app.

No sign-up, no analytics trackers, and no central database. Your notes, routines, and profiles stay on your device (`localStorage` and `IndexedDB`), and peer circles use client-side **AES-256-GCM** encryption before touching any relay.

- **Android APK (Latest Release):** [Download from GitHub Releases](https://github.com/terrian1337/frontline/releases/latest)

---

## Install on Android

1. Open [**GitHub Releases**](https://github.com/terrian1337/frontline/releases/latest) and download **`Frontline-v*.apk`**.
2. Tap the downloaded `.apk` file to install it.

### Automatic Updates with Obtainium (Optional)

You can track new Frontline releases automatically without Google Play using **Obtainium**:

1. Install **Obtainium** on your Android device.
2. Tap **Add App** and paste:
   ```text
   https://github.com/terrian1337/frontline
   ```

---

## What's Inside the Suite

### Communication & Encrypted Peer Circles
- **Frontline Social** — Local-first social feed, Live Circles, Friend Directory, and profile-based posting over encrypted MQTT + P2P WebRTC media.
- **Frontline Messenger** — End-to-end encrypted DMs and group threads, P2P voice/video calls, and a Body Doubling focus timer.
- **Frontline Channels** — Topic-based encrypted peer channels with background sync.
- **Frontline Moments** — 24-hour ephemeral check-ins for private circles.
- **Public Profiles** — Shareable profile cards with PluralKit-compatible import/sync.

### Grounding, Safety & Daily Support
- **Frontline Hub & Routines** — Daily check-ins, routines, and lightweight care tracking.
- **Fronting Board & Handoff & Meds** — Active fronter tracking, shift handoff notes, and medication logs.
- **Live Care Card** — Shareable communication cards for boundaries, sensory preferences, and support needs.
- **Frontline Grounding & Nightstand** — Quick sensory grounding tools and low-stimulation nighttime support.
- **Frontline Journal & Polls, Headspace & Patterns** — Private journaling, headspace mapping, and pattern logs.
- **Frontline Gatekeeper** — Optional quick lock and privacy controls.

### Portability & Self-Hosting
- **Frontline Exporter & Recovery** — Export/import full JSON backups or restore across devices with a 12-word Recovery Phrase or Recovery Kit.
- **Frontline Stash** — Passphrase-encrypted (`AES-GCM`) personal vault.
- **Server Peer & Self-Host** — Run your own static copy of Frontline or a lightweight peer relay helper.

---

## Privacy & Architecture

- **Zero-Server Storage:** User data lives in your browser or on-device Android WebView (`https://localhost` via Capacitor 7), never on a central server.
- **Client-Side Encryption:** Live Circles, DMs, and channels derive keys locally and encrypt payloads with Web Crypto (`AES-256-GCM`) before sending over `wss://` MQTT relays.
- **Verifiable & Open:** Static HTML/JS pages built into `dist/` via `build.py`, with no hidden tracking SDKs.

---

## Run Locally or Build from Source

### Local Web Server
```bash
python3 build.py
python3 dev_server.py
```
Then open `http://localhost:8080` in your browser.

### Build the Android APK
GitHub Actions automatically builds both debug and signed release APKs in [`.github/workflows/build-android-apk.yml`](.github/workflows/build-android-apk.yml) using Capacitor 7.

To build locally (requires Node.js 20, Python 3, and Android SDK / Java 21):
```bash
python3 build.py
npm install
npx cap add android   # first time only
python3 scripts/configure_android.py
npx cap sync android
cd android && ./gradlew assembleDebug
```
