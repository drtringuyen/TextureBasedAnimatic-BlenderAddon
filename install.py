import os
import sys
import json
import shutil
import socket
from datetime import datetime

ADDON_NAME = "TextureBasedAnimatic"
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))
SOURCE_DIR = os.path.join(PROJECT_ROOT, "addons", ADDON_NAME)
BUILD_INFO_PATH = os.path.join(SOURCE_DIR, "build_info.json")


def find_blender_addons_dir():
    appdata = os.environ.get("APPDATA", "")
    blender_root = os.path.join(appdata, "Blender Foundation", "Blender")
    if os.path.isdir(blender_root):
        versions = sorted(
            [v for v in os.listdir(blender_root) if v[0].isdigit()],
            reverse=True,
        )
        if versions:
            return os.path.join(blender_root, versions[0], "scripts", "addons")
    return None


def copy_addon(target_dir):
    target = os.path.join(target_dir, ADDON_NAME)
    if os.path.exists(target):
        shutil.rmtree(target)
    shutil.copytree(SOURCE_DIR, target)
    print(f"Copied  {ADDON_NAME}  ->  {target}")


def write_build_info():
    timestamp = datetime.now().strftime("%d/%m/%y %H:%M")
    with open(BUILD_INFO_PATH, "w") as f:
        json.dump({"last_build_time": timestamp}, f)
    print(f"Build timestamp: {timestamp}")


def reload_in_blender():
    code = (
        "import bpy, sys\n"
        f"addon = '{ADDON_NAME}'\n"
        "bpy.ops.preferences.addon_disable(module=addon)\n"
        "dead = [k for k in sys.modules if k == addon or k.startswith(addon + '.')]\n"
        "[sys.modules.pop(k) for k in dead]\n"
        "bpy.ops.preferences.addon_enable(module=addon)\n"
        "print('Addon reloaded:', addon)\n"
    )
    msg = json.dumps({"type": "execute_python", "code": code}) + "\n"
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(3)
            s.connect(("localhost", 9876))
            s.sendall(msg.encode())
        print("Reload signal sent to Blender via MCP (port 9876)")
    except Exception as e:
        print(f"MCP reload skipped (Blender not running?): {e}")


if __name__ == "__main__":
    target_dir = find_blender_addons_dir()
    if not target_dir:
        print("ERROR: Could not find Blender addons directory. Set BLENDER_ADDONS_DIR env var.")
        sys.exit(1)

    write_build_info()
    copy_addon(target_dir)
    reload_in_blender()
