# Frontline Android APK Wrapper (Phase 2)

This folder adds a Capacitor Android build pipeline around Frontline's existing `build.py` and `dist/` output without modifying any of your web pages.

## What Is Included

- `package.json` -- Capacitor 7 core, CLI, Android platform, and the App, Filesystem, and Share plugins expected by Frontline's Phase 1 layout adapter.
- `capacitor.config.json` -- Serves `dist/` over `https://localhost` (`androidScheme: "https"`) so Web Crypto (`AES-256-GCM`), `localStorage`, `IndexedDB`, and `wss://` relays all work offline and online.
- `scripts/configure_android.py` -- Automatically adds `INTERNET`, `ACCESS_NETWORK_STATE`, `RECORD_AUDIO`, `CAMERA`, and `MODIFY_AUDIO_SETTINGS` to `AndroidManifest.xml`.
- `assets/icon-only.png` & `assets/icon-foreground.png` -- Copied from `favicons/icon-512x512.png` for Android adaptive launcher icons.
- `.github/workflows/build-android-apk.yml` -- GitHub Actions workflow that builds `dist/` and compiles an APK in the cloud without needing Android Studio installed locally.

## How to Use It

1. Extract this zip into the root of your Frontline repository (the same folder that contains `build.py`, `pages.json`, `apps/`, and `layout/`).
2. Commit and push to GitHub.
3. Open the **Actions** tab on GitHub and run **Build Frontline Android APK**.
   - Even with zero secrets configured, it will build and attach `frontline-debug-apk` (`app-debug.apk`) for testing on your Android phone.

## Optional: Signing Release APKs for Public Download

To produce a signed `app-release.apk` you can host on `/FrontlineHost/` or GitHub Releases:

1. Generate a keystore once on your computer (requires Java `keytool`):
   ```bash
   keytool -genkey -v -keystore frontline-release.jks -keyalg RSA -keysize 2048 -validity 10000 -alias frontline
   ```
2. Base64-encode the `.jks` file:
   - Linux/macOS: `base64 -w 0 frontline-release.jks`
   - Windows PowerShell: `[Convert]::ToBase64String([IO.File]::ReadAllBytes("frontline-release.jks"))`
3. In your GitHub repo, go to **Settings -> Secrets and variables -> Actions** and add:
   - `ANDROID_KEYSTORE_BASE64`
   - `ANDROID_KEYSTORE_PASSWORD`
   - `ANDROID_KEY_ALIAS` (`frontline`)
   - `ANDROID_KEY_PASSWORD`
4. Re-run **Build Frontline Android APK** to get `frontline-release-apk`.
