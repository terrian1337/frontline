import os
import xml.etree.ElementTree as ET

MANIFEST_PATH = os.path.join("android", "app", "src", "main", "AndroidManifest.xml")

REQUIRED_PERMISSIONS = [
    "android.permission.INTERNET",
    "android.permission.ACCESS_NETWORK_STATE",
    "android.permission.RECORD_AUDIO",
    "android.permission.CAMERA",
    "android.permission.MODIFY_AUDIO_SETTINGS",
]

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

if __name__ == "__main__":
    main()
