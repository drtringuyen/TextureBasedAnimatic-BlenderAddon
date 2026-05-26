import os
import zipfile

ADDON_NAME = "TextureBasedAnimatic"
SOURCE_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "addons", ADDON_NAME)
OUTPUT_ZIP = os.path.join(os.path.dirname(os.path.abspath(__file__)), f"{ADDON_NAME}.zip")

EXCLUDE_FILES = {"build_info.json"}


def zip_addon():
    with zipfile.ZipFile(OUTPUT_ZIP, "w", zipfile.ZIP_DEFLATED) as zf:
        for root, dirs, files in os.walk(SOURCE_DIR):
            dirs[:] = [d for d in dirs if d != "__pycache__"]
            for file in files:
                if file in EXCLUDE_FILES:
                    continue
                filepath = os.path.join(root, file)
                arcname = os.path.join(ADDON_NAME, os.path.relpath(filepath, SOURCE_DIR))
                zf.write(filepath, arcname)
    print(f"Created: {OUTPUT_ZIP}")


if __name__ == "__main__":
    zip_addon()
