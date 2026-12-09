# Installation

`compas_blender` requires COMPAS 3 and Blender 4.2 or newer. Its Blender
features must run inside Blender. See the [migration notes](migration.md) for
tested versions and limitations.

## Blender extension

COMPAS is distributed as a
[Blender extension](https://docs.blender.org/manual/en/latest/advanced/extensions/index.html)
for Blender 4.2 and newer. The extension is self-contained: it bundles `compas`,
`compas_blender` and their dependencies (except `numpy`, which ships with Blender),
so nothing needs to be installed into Blender's Python environment manually.

Blender ships different versions of Python, and some dependencies contain compiled
code, so there is one extension package per Blender version range and platform:

| Blender | Extension package |
|---|---|
| 4.2 to 5.0 | `compas-<version>-blender4.2-<platform>.zip` |
| 5.1 and newer | `compas-<version>-blender5.1-<platform>.zip` |

where `<platform>` is one of `windows_x64`, `windows_arm64` (Blender 5.1+ only),
`macos_arm64`, `macos_x64` (Blender 4.2 to 5.0 only) or `linux_x64`.

1. Download the package for your Blender version and platform from the
   [releases](https://github.com/compas-dev/compas_blender/releases).
2. In Blender, open *Edit > Preferences > Get Extensions*.
3. In the drop-down menu in the top right corner, select *Install from Disk...*
   and pick the downloaded `.zip` file.

Alternatively, drag and drop the `.zip` file onto the Blender window, or install it
from the command line:

```bash
blender --command extension install-file -r user_default -e compas-<version>-blender5.1-macos_arm64.zip
```

Once the extension is enabled, `compas` and `compas_blender` can be imported in the
Python console, in scripts in the Text Editor, and from other add-ons. To update,
install the newer package in the same way; to uninstall, remove the extension from
the *Get Extensions* panel.

## Outside Blender

```bash
pip install compas_blender
```

The Blender-specific modules import `bpy` and `mathutils`, which only exist
inside Blender. Do not install unrelated packages with these names as substitutes.

## Development

```bash
git clone https://github.com/compas-dev/compas_blender.git
cd compas_blender
uv sync --group dev --group docs
uv run pytest
uv run mkdocs serve
```

Tests that need Blender skip outside it. Run `tests/test_compas3.py` inside
Blender to check drawing and geometry integration.

To build the extension packages, you need a Blender executable (4.2 or newer):

```bash
uv run invoke build-blender-extension --blender /Applications/Blender.app/Contents/MacOS/Blender
```

This builds the `compas_blender` wheel, takes `compas` from PyPI (or from
`--compas`, for example a local checkout), downloads the wheels of all dependencies
for every supported platform and Python version, and writes the packages to
`dist/blender`. See `extensions/blender/README.md` for more options.
