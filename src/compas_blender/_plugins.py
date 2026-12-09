"""Host-independent entry point for COMPAS plugin discovery."""

from compas.plugins import plugin


@plugin(category="factories", requires=["bpy"])
def register_scene_operations():
    """Register the Blender scene operations only when their host is available."""
    from compas_blender.scene import register_scene_operations as register_host

    register_host()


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
