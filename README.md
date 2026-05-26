# Texture Based Animatic

Create animatic sequences using texture-based previews in Blender.

## Installation

### Traditional Zip
```bash
python zip_addon.py
```
Install the resulting `TextureBasedAnimatic.zip` via **Edit > Preferences > Add-ons > Install**.

### Blender Extension
```bash
python build_extension.py
```
Submit `TextureBasedAnimatic-extension.zip` to [extensions.blender.org](https://extensions.blender.org/).

## Development Workflow

1. Edit addon code in your IDE
2. Run `install.py` from the terminal
3. Blender auto-reloads via MCP (port 9876) if running
4. See changes instantly in the **Texture Animatic** N-Panel

```bash
python install.py
```

## Project Structure

```
TextureBasedAnimatic-BlenderAddon/
├── addons/TextureBasedAnimatic/
│   ├── __init__.py       # bl_info + register/unregister
│   ├── properties.py     # PropertyGroup
│   ├── panels.py         # N-Panel UI
│   └── infos.py          # Operators (Build, Reload, Debug, Console, Clear)
├── manifest.toml         # Blender Extension metadata
├── install.py            # Copy + MCP auto-reload
├── zip_addon.py          # Package as traditional zip
└── build_extension.py    # Package as Blender Extension
```

## Requirements

- Blender 4.0+
- Python 3.x (bundled with Blender)
