import os
import xml.etree.ElementTree as ET

MANIFEST_PATH = os.path.join("android", "app", "src", "main", "AndroidManifest.xml")
RES_DIR = os.path.join("android", "app", "src", "main", "res")
DIST_DIR = "dist"

REQUIRED_PERMISSIONS = [
    "android.permission.INTERNET",
    "android.permission.ACCESS_NETWORK_STATE",
    "android.permission.RECORD_AUDIO",
    "android.permission.CAMERA",
    "android.permission.MODIFY_AUDIO_SETTINGS",
    "android.permission.POST_NOTIFICATIONS",
]

ADAPTIVE_ICON_XML = """<?xml version="1.0" encoding="utf-8"?>
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">
    <background android:drawable="@color/ic_launcher_background"/>
    <foreground android:drawable="@mipmap/ic_launcher_foreground"/>
</adaptive-icon>
"""

ICON_BG_COLORS_XML = """<?xml version="1.0" encoding="utf-8"?>
<resources>
    <color name="ic_launcher_background">#0d0f14</color>
</resources>
"""

ANDROID_NAV_HEAD_SCRIPT = """<script id="fl-android-nav-norm">
(function () {
  try {
    var p = window.location.pathname || "/";
    if (/\\/index\\.html$/i.test(p)) {
      var clean = p.replace(/\\/index\\.html$/i, "/");
      history.replaceState(null, "", clean + window.location.search + window.location.hash);
    }
  } catch (_) {}
})();
</script>
"""

ANDROID_NAV_CLICK_SCRIPT = """<script id="fl-android-nav-fix">
(function () {
  if (window.__flAndroidNavFixInstalled) return;
  window.__flAndroidNavFixInstalled = true;
  document.addEventListener("click", function (e) {
    try {
      if (e.defaultPrevented) return;
      if (e.target && e.target.closest && e.target.closest(".fl-nav-pin-btn")) return;
      var a = e.target && e.target.closest ? e.target.closest("a") : null;
      if (!a) return;
      if (a.hasAttribute("download")) return;
      var raw = a.getAttribute("href") || "";
      if (!raw || raw.charAt(0) === "#" || raw.indexOf("mailto:") === 0 || raw.indexOf("tel:") === 0 || raw.indexOf("javascript:") === 0 || raw.indexOf("blob:") === 0 || raw.indexOf("data:") === 0) return;
      var u = new URL(raw, window.location.href);
      if (u.origin !== window.location.origin) return;
      var path = u.pathname || "/";
      if (path.slice(-1) === "/") {
        e.preventDefault();
        var drawer = document.getElementById("fl-nav-drawer");
        var backdrop = document.getElementById("fl-nav-backdrop");
        if (drawer) drawer.classList.remove("open");
        if (backdrop) backdrop.classList.remove("open");
        window.location.assign(path + "index.html" + u.search + u.hash);
      }
    } catch (_) {}
  }, false);
})();
</script>
"""


def fix_adaptive_icons():
    colors_dir = os.path.join(RES_DIR, "values")
    os.makedirs(colors_dir, exist_ok=True)
    bg_color_file = os.path.join(colors_dir, "ic_launcher_background.xml")
    with open(bg_color_file, "w", encoding="utf-8") as f:
        f.write(ICON_BG_COLORS_XML)

    anydpi_dir = os.path.join(RES_DIR, "mipmap-anydpi-v26")
    if os.path.isdir(anydpi_dir):
        for name in ("ic_launcher.xml", "ic_launcher_round.xml"):
            path = os.path.join(anydpi_dir, name)
            if os.path.exists(path):
                with open(path, "w", encoding="utf-8") as f:
                    f.write(ADAPTIVE_ICON_XML)
                print(f"Fixed adaptive icon reference in {path}")


def patch_dist_navigation():
    if not os.path.isdir(DIST_DIR):
        print(f"Warning: {DIST_DIR} not found, skipping Android navigation patch.")
        return

    patched = 0
    for root_dir, _, files in os.walk(DIST_DIR):
        for fn in files:
            if not fn.lower().endswith(".html"):
                continue
            fpath = os.path.join(root_dir, fn)
            with open(fpath, "r", encoding="utf-8") as f:
                html = f.read()

            changed = False
            if 'id="fl-android-nav-norm"' not in html:
                if "<head>" in html:
                    html = html.replace("<head>", "<head>\n" + ANDROID_NAV_HEAD_SCRIPT, 1)
                    changed = True
                elif "<head " in html:
                    idx = html.find(">", html.find("<head "))
                    if idx != -1:
                        html = html[: idx + 1] + "\n" + ANDROID_NAV_HEAD_SCRIPT + html[idx + 1 :]
                        changed = True

            if 'id="fl-android-nav-fix"' not in html:
                if "</body>" in html:
                    html = html.replace("</body>", ANDROID_NAV_CLICK_SCRIPT + "\n</body>", 1)
                    changed = True
                else:
                    html = html + "\n" + ANDROID_NAV_CLICK_SCRIPT
                    changed = True

            if changed:
                with open(fpath, "w", encoding="utf-8") as f:
                    f.write(html)
                patched += 1

    print(f"Patched Android navigation in {patched} HTML file(s) under {DIST_DIR}/.")


def main():
    if not os.path.exists(MANIFEST_PATH):
        raise FileNotFoundError(f"Missing {MANIFEST_PATH}. Run 'npx cap add android' first.")

    ET.register_namespace("android", "http://schemas.android.com/apk/res/android")
    tree = ET.parse(MANIFEST_PATH)
    root = tree.getroot()
    ns = "{http://schemas.android.com/apk/res/android}"

    existing = set()
    for elem in root.findall("uses-permission"):
        name = elem.get(ns + "name")
        if name:
            existing.add(name)

    for perm in REQUIRED_PERMISSIONS:
        if perm not in existing:
            el = ET.Element("uses-permission")
            el.set(ns + "name", perm)
            root.append(el)
            print(f"Added permission: {perm}")

    tree.write(MANIFEST_PATH, encoding="utf-8", xml_declaration=True)
    print("AndroidManifest.xml configured.")

    fix_adaptive_icons()
    patch_dist_navigation()


if __name__ == "__main__":
    main()
