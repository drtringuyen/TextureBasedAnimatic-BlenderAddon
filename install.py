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


MCP_HOST = "localhost"
MCP_PORT = 9876


def reload_in_blender():
    code = f"""
import sys, bpy
addon = "{ADDON_NAME}"
bpy.ops.preferences.addon_disable(module=addon)
mods = [k for k in sys.modules if k == addon or k.startswith(addon + ".")]
for m in mods: del sys.modules[m]
bpy.ops.preferences.addon_enable(module=addon)
result = {{"status": "reloaded"}}
"""
    request = json.dumps({"type": "execute", "code": code, "strict_json": False}) + "\0"
    try:
        with socket.socket() as s:
            s.settimeout(10.0)
            s.connect((MCP_HOST, MCP_PORT))
            s.sendall(request.encode("utf-8"))
            buf = bytearray()
            while True:
                chunk = s.recv(65536)
                if not chunk:
                    break
                buf.extend(chunk)
                if b"\0" in buf:
                    break
        response = json.loads(buf.split(b"\0")[0].decode())
        if response.get("status") == "error":
            print(f"MCP error: {response.get('message', 'unknown')}")
        else:
            print(f"Addon reloaded in Blender")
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
