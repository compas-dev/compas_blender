# Deferred migration work

## Release and installation

- Validate clean installations and upgrades of the Blender extension packages,
  including Blender 4.2 LTS (Python 3.11) and 5.1+ (Python 3.13).

## Remaining API and documentation work

- Expand the operation-level backend tests beyond the cases in
  `tests/test_compas3.py`; see [migration notes](docs/migration.md) for gaps.
- Migrate the archived Sphinx guides to the docs, and add docstrings to the undocumented API.
- Expand Ruff coverage to restored sources as they are modernized.
- Coordinate core Brep/NURBS operation plugins with external kernel maintainers.
- Revisit material node handling before claiming Blender 6 support.
