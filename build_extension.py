import os
import shutil
import zipfile

ADDON_NAME = "TextureBasedAnimatic"
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
SOURCE_DIR = os.path.join(PROJECT_ROOT, "addons", ADDON_NAME)
MANIFEST_SRC = os.path.join(PROJECT_ROOT, "manifest.toml")
OUTPUT_ZIP = os.path.join(PROJECT_ROOT, f"{ADDON_NAME}-extension.zip")

EXCLUDE_FILES = {"build_info.json"}


def build_extension():
    manifest_dst = os.path.join(SOURCE_DIR, "blender_manifest.toml")
    shutil.copy(MANIFEST_SRC, manifest_dst)
    try:
        with zipfile.ZipFile(OUTPUT_ZIP, "w", zipfile.ZIP_DEFLATED) as zf:
            for root, dirs, files in os.walk(SOURCE_DIR):
                dirs[:] = [d for d in dirs if d != "__pycache__"]
                for file in files:
                    if file in EXCLUDE_FILES:
                        continue
                    filepath = os.path.join(root, file)
                    arcname = os.path.relpath(filepath, SOURCE_DIR)
                    zf.write(filepath, arcname)
    finally:
        if os.path.exists(manifest_dst):
            os.remove(manifest_dst)
    print(f"Created extension: {OUTPUT_ZIP}")


if __name__ == "__main__":
    build_extension()
