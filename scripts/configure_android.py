import os
import glob
import shutil
import xml.etree.ElementTree as ET

RES_DIR = os.path.join("android", "app", "src", "main", "res")
MANIFEST_PATH = os.path.join("android", "app", "src", "main", "AndroidManifest.xml")

REQUIRED_PERMISSIONS = [
    "android.permission.INTERNET",
    "android.permission.ACCESS_NETWORK_STATE",
    "android.permission.RECORD_AUDIO",
    "android.permission.CAMERA",
    "android.permission.MODIFY_AUDIO_SETTINGS",
]


def fix_adaptive_icons():
    anydpi_dir = os.path.join(RES_DIR, "mipmap-anydpi-v26")
    if not os.path.isdir(anydpi_dir):
        return

    # Check if any mipmap-* folder actually has ic_launcher_background.*
    bg_files = glob.glob(os.path.join(RES_DIR, "mipmap-*", "ic_launcher_background.*"))
    fg_files = glob.glob(os.path.join(RES_DIR, "mipmap-*", "ic_launcher_foreground.*"))

    if not fg_files and os.path.exists(os.path.join("assets", "icon-foreground.png")):
        target_dir = os.path.join(RES_DIR, "mipmap-xxxhdpi")
        os.makedirs(target_dir, exist_ok=True)
        shutil.copy2(
            os.path.join("assets", "icon-foreground.png"),
            os.path.join(target_dir, "ic_launcher_foreground.png"),
        )
        print("Copied assets/icon-foreground.png to mipmap-xxxhdpi/ic_launcher_foreground.png")

    if not bg_files:
        values_dir = os.path.join(RES_DIR, "values")
        os.makedirs(values_dir, exist_ok=True)
        bg_color_xml = os.path.join(values_dir, "ic_launcher_background.xml")
        if not os.path.exists(bg_color_xml):
            with open(bg_color_xml, "w", encoding="utf-8") as f:
                f.write(
                    '<?xml version="1.0" encoding="utf-8"?>\n'
                    "<resources>\n"
                    '    <color name="ic_launcher_background">#0d0f14</color>\n'
                    "</resources>\n"
                )
            print("Created res/values/ic_launcher_background.xml (#0d0f14)")

        for xml_name in ("ic_launcher.xml", "ic_launcher_round.xml"):
            xml_path = os.path.join(anydpi_dir, xml_name)
            if os.path.exists(xml_path):
                with open(xml_path, "r", encoding="utf-8") as f:
                    content = f.read()
                if "@mipmap/ic_launcher_background" in content:
                    content = content.replace(
                        "@mipmap/ic_launcher_background",
                        "@color/ic_launcher_background",
                    )
                    with open(xml_path, "w", encoding="utf-8") as f:
                        f.write(content)
                    print(f"Updated {xml_name} to use @color/ic_launcher_background")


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


if __name__ == "__main__":
    main()
