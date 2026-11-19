"""Host-independent entry point for COMPAS plugin discovery."""

from compas.plugins import plugin


@plugin(category="factories", requires=["bpy"])
def register_scene_objects():
    """Register scene objects only when their host is available."""
    from compas_blender.scene import register_scene_objects as register_host

    register_host()


@plugin(category="drawing-utils", requires=["bpy"])
def clear(guids=None):
    """Run the host drawing hook."""
    import compas_blender

    compas_blender.clear(guids=guids)


@plugin(category="drawing-utils", requires=["bpy"])
def after_draw(drawn_objects):
    """Run the host drawing hook."""
    import compas_blender

    compas_blender.redraw()


@plugin(category="booleans", pluggable_name="_boolean_union_mesh_mesh", requires=["bpy"])
def boolean_union_mesh_mesh(A, B):
    """Compute a triangle-mesh boolean using the host kernel."""
    from compas_blender.geometry.booleans import boolean_union_mesh_mesh as operation

    return operation(A, B)


@plugin(category="booleans", pluggable_name="_boolean_difference_mesh_mesh", requires=["bpy"])
def boolean_difference_mesh_mesh(A, B):
    """Compute a triangle-mesh boolean using the host kernel."""
    from compas_blender.geometry.booleans import boolean_difference_mesh_mesh as operation

    return operation(A, B)


@plugin(category="booleans", pluggable_name="_boolean_intersection_mesh_mesh", requires=["bpy"])
def boolean_intersection_mesh_mesh(A, B):
    """Compute a triangle-mesh boolean using the host kernel."""
    from compas_blender.geometry.booleans import boolean_intersection_mesh_mesh as operation

    return operation(A, B)
