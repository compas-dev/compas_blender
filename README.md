# compas_blender

[![Made with COMPAS](https://compas.dev/badge.svg)](https://compas.dev/mission-control/#compas_blender)
[![build](https://github.com/compas-dev/compas_blender/actions/workflows/build.yml/badge.svg?branch=main)](https://github.com/compas-dev/compas_blender/actions/workflows/build.yml)
[![PyPI](https://img.shields.io/pypi/v/compas_blender.svg)](https://pypi.org/project/compas_blender/)
[![Python versions](https://img.shields.io/pypi/pyversions/compas_blender.svg)](https://pypi.org/project/compas_blender/)
[![pip downloads](https://img.shields.io/pypi/dm/compas_blender)](https://pypi.org/project/compas_blender/)
[![License](https://img.shields.io/github/license/compas-dev/compas_blender.svg)](LICENSE)

Blender integration for the [COMPAS](https://compas.dev/) framework. It converts between COMPAS and Blender geometry and draws COMPAS scenes in Blender.

Until COMPAS 2, this package was part of the `compas` distribution. It now has
its own repository, with its Git history preserved; see [HISTORY.md](HISTORY.md).

## Installation

In Blender 4.2 or newer, install COMPAS as a Blender extension: download the
package for your Blender version and platform from the
[latest release](https://github.com/compas-dev/compas_blender/releases/latest)
and install it from *Edit > Preferences > Get Extensions*. Outside Blender:

```bash
pip install compas_blender
```

Requires COMPAS 3 and Python 3.11 or newer.

See [Installation](https://compas.dev/compas_blender/latest/installation/) for details and
[Migration](https://compas.dev/compas_blender/latest/migration/) for what changed since COMPAS 2.

## Documentation

- [Documentation](https://compas.dev/compas_blender/)
- [Changelog](CHANGELOG.md)
- [COMPAS core](https://compas.dev/compas/)

## Questions and feedback

Ask questions on the [forum](https://forum.compas-framework.org/) and report
bugs on the [issue tracker](https://github.com/compas-dev/compas_blender/issues).

## Development

```bash
uv sync --group docs
uv run pytest
uv run ruff check .
uv run mkdocs serve
```

Host modules such as `bpy` and `mathutils` come from Blender; do not install unrelated packages with
these names as substitutes. See [CONTRIBUTING.md](CONTRIBUTING.md) for the
checks and the release process.

## License

MIT; see [LICENSE](LICENSE).
