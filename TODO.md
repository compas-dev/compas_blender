# Deferred migration work

## Release and installation

- Set an independent release version and synchronize metadata, `__version__`,
  dependency bounds, and release notes. Development versions are now `3.0.0.dev0`; select and publish the final
  candidate versions in dependency order.
- Validate clean host installations, upgrades, and packaged assets. Live source
  imports and temporary filesystem tests do not establish installer support.
- Validate additional host versions with Python 3.12+.
- Configure release remotes and trusted publishing before publishing.

## Remaining API and documentation work

- Expand the operation-level backend tests beyond the cases in
  `tests/test_compas3.py`; see [migration notes](docs/migration.md) for gaps.
- Migrate archived Sphinx pages and remaining source docstrings to Markdown.
- Expand Ruff coverage to restored sources as they are modernized.
- Replace historical Blender Python-path installers with a tested pip workflow.
- Coordinate core Brep/NURBS operation plugins with external kernel maintainers.
- Revisit material node handling before claiming Blender 6 support.
