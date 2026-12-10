# Changelog

## Unreleased

### Added

### Changed

- Rewrite the README with current installation and documentation links, and badges for COMPAS Mission Control, the build, PyPI, Python versions, downloads and the license.

### Removed


## [3.0.0] 2026-12-10

- Remove `compas_blender.__all_plugins__`, which COMPAS 3 no longer reads. Plugins are registered through the `compas.plugins` entry points.
- Update the end year of the copyright in `LICENSE` to 2026.
- Rewrite the installation, development and release instructions for the Blender extension, the PyPI package and uv, and drop the pre-release development notes and versions.
- Build the docs with MkDocs Material, an API reference from the docstrings, and versions deployed with mike, with the COMPAS logo, favicon and version selector of the COMPAS docs.
- Remove the undocumented `parent` parameter from the docstring of `BlenderSceneObject.create_collection`, which does not take it.
- Declare `__all__` in `compas_blender.scene`, listing the names it re-exports. Star imports now import only those names.
- Run CI and releases with `compas-actions` v2: lint, tests on Python 3.11 and 3.13, and distribution checks on every pull request; release pull requests from the `prepare release` workflow; publishing to PyPI with trusted publishing, a GitHub release with the Blender extension packages, and versioned docs when a release pull request merges.
- Manage the project with uv: dependency groups replace the `dev` and `docs` extras, and `uv.lock` pins the environments. The version is read from `compas_blender.__version__` and bumped with bump-my-version, starting from `2.15.0`, the version the extracted code reported.
- Register a detector for the `"Blender"` context, so `Scene()` selects it in Blender also when other visualisation packages are installed.
- Draw scenes through `draw` and `clear` operations of the `"Blender"` context, for the stable scene objects of COMPAS core. The classes in `compas_blender.scene` become transient drawing helpers, and scene objects no longer take the `collection`, `show_wire`, or `domain` options.
- Draw shapes, surfaces, planar regions, Breps, and node and vertex spheres with the current core conversions. Shape objects keep their `u` and `v` resolution themselves.
- Register mesh Booleans under the current core extension points, accept NumPy buffers, and remove the stale COMPAS 2 registrations from `compas_blender.geometry`.
- Distribute COMPAS for Blender 4.2+ as a Blender extension bundling `compas`,
  `compas_blender` and their dependencies, ported from COMPAS 2.16.0. Build it with
  `invoke build-blender-extension`; the `blender_extension` workflow attaches the
  packages to GitHub releases.
- Support Python 3.11 again, for Blender 4.2 LTS to 5.0.
- Fix `compas_blender.redraw` raising `RuntimeError` when Blender runs in background mode.
- Remove `compas_blender.install`, `compas_blender.print_python_path` and the
  `INSTALLABLE_PACKAGES`, `SUPPORTED_VERSIONS`, `DEFAULT_VERSION` and
  `INSTALLATION_ARGUMENTS` constants. Install COMPAS in Blender as an extension instead.
- Migrate plugin discovery and scene drawing to the COMPAS 3 development API.
- Add PlanarRegion and PolygonalSurface visualization and host regression tests.

- Extract `compas_blender` into an independent repository with filtered Git history.
- Restore all package sources and assets from COMPAS `6fb509e1f1a`.
- Add packaging, CI, release scaffolding, development tasks, and documentation.

## Historical changes

The recovered code reports version `2.15.0`. Earlier package changes are retained
in Git history. This repository has not made a standalone release.
