# COMPAS 3 migration

This checkout targets Python 3.12+ and the COMPAS `remove-future` development
API. The migration was tested live in Blender 5.2.3. Core and bindings now advertise `3.0.0.dev0`, so local editable installs can use
normal dependency resolution. Install the core and binding checkouts together:

```sh
python -m pip install -e ../compas.remove-future-fix -e .
```

Grasshopper also needs the sibling Rhino checkout in the same install command.
Brep's non-Rhino provider is `compas_brep[occ]>=0.5.0.dev0`; it is pip-installable
and discovered through package metadata.

## Changes

- Lightweight `compas.plugins` package entry points replace package scanning.
- Host scene implementations use the current core item and transformation APIs.
- `Pointcloud`, `PlanarRegion`, and `PolygonalSurface` have scene registrations.
- Analytic surfaces draw through sampled meshes; native Rhino NURBS surfaces
  remain native in Rhino and Grasshopper.
- Unbounded Hyperbola/Parabola visualization samples parameter range `[-1, 1]`;
  pass `domain=(start, end)` when creating a scene object to choose another range.
- Use `Scene(context="Blender")` and `SceneObject(item=geometry, context=...)`.
  Automatic context selection is ambiguous when multiple frontends register.

## Validation

`tests/test_compas3.py` exercises all 32 concrete geometry/datastructure drawing
fixtures in the actual host. Running it outside the host skips those tests and
does not validate drawing. Run `pytest tests/test_compas3.py` inside the host's
Python runtime with the core and binding checkouts installed.

`invoke lint`, `invoke build`, `invoke docs`, and the remaining helper tests run
outside the host. Install the `dev` and `docs` extras for tooling. Legacy installer
filesystem tests operate only on temporary directories; no host installation
was changed by the migration checks.

## Remaining limitations

Core Brep drawing is tested with the pip-installable `compas_brep[occ]` provider.
Use `compas.geometry.Brep` in new code. The external `compas_brep.Brep` class is
also registered for compatibility. Version 0.5.0.dev0 adds automatic discovery;
manual OCC module registration is no longer required. Rhino's native provider is
preferred within Rhino; avoid passing payloads from different kernels into a
single active core backend.

NURBS drawing similarly needs an evaluation backend;
Blender is a sampled display frontend, not a NURBS geometry kernel. The older
native control-net conversion helper cannot represent arbitrary NURBS knot data.
Blender 5.2 warns that `Material.use_nodes` will be removed in Blender 6; this
migration targets 5.2 and does not claim Blender 6 support.
