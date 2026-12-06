# COMPAS 3 migration

This checkout targets Python 3.11+ and the COMPAS `remove-future` development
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
- `compas_blender` registers `draw` and `clear` operations for the `"Blender"`
  context instead of Blender-specific scene-object classes. Scene objects keep
  their core types, and the classes in `compas_blender.scene` are transient
  drawing helpers.
- Scene objects no longer accept Blender-specific options such as
  `collection`, `show_wire`, or `domain`. Objects are drawn in the scene
  collection, and shapes use the `u` and `v` of the core scene object.
- `Pointcloud`, `PlanarRegion`, and `PolygonalSurface` can be drawn.
- Analytic surfaces draw through sampled meshes; native Rhino NURBS surfaces
  remain native in Rhino and Grasshopper.
- Unbounded Hyperbola/Parabola visualization samples parameter range `[-1, 1]`.
- `Scene()` selects the `"Blender"` context in Blender, also when other
  visualisation packages are installed. Pass `Scene(context="Blender")` or
  `scene.draw(context="Blender")` to choose it explicitly.
- `scene.draw()` no longer redraws the window; call `compas_blender.redraw()`
  when needed.

## Validation

`tests/test_compas3.py` exercises all 32 concrete geometry/datastructure drawing
fixtures in the actual host. Running it outside the host skips those tests and
does not validate drawing. Run `pytest tests/test_compas3.py` inside the host's
Python runtime with the core and binding checkouts installed.

`invoke lint`, `invoke build`, `invoke docs`, and the remaining helper tests run
outside the host. Install the `dev` and `docs` extras for tooling.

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
