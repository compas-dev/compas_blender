# compas_blender

Blender integration for the COMPAS framework.

Until COMPAS 2, this package was part of the `compas` distribution. It was
extracted with its Git history before its removal in `7e009ac0dd6`; see
[HISTORY.md](HISTORY.md) for provenance.

## Installation

In Blender 4.2 or newer, install COMPAS as a Blender extension: download the
package for your Blender version and platform from the
[releases](https://github.com/compas-dev/compas_blender/releases) and install it
from *Edit > Preferences > Get Extensions*. See
[Installation](docs/installation.md) for details. Outside Blender:

```bash
pip install compas_blender
```

Requires COMPAS 3. See the [documentation](https://compas.dev/compas_blender/)
and the [migration notes](docs/migration.md) for what changed since COMPAS 2.

## Development

```bash
uv sync --group dev --group docs
uv run pytest
uv run ruff check .
uv run mkdocs serve
```

Host modules such as `bpy` and `mathutils` come from Blender. Do not install
unrelated packages with these names as substitutes.

## Repository layout

- `src/compas_blender`: original integration code and assets.
- `tests`: host-independent behavior checks and optional host smoke tests.
- `docs`: standalone MkDocs documentation.
- `archive/compas-docs`: host-specific documentation recovered from COMPAS.
- `provenance`: original blob inventory and original-to-filtered commit maps.

See [CONTRIBUTING.md](CONTRIBUTING.md) for checks and releases.

## License

MIT. The original COMPAS Association copyright notice is preserved in [LICENSE](LICENSE).
