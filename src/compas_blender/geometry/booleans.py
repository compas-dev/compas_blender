import bpy  # type: ignore
from compas.plugins import plugin


@plugin(category="booleans", requires=["bpy"])
def boolean_union_mesh_mesh(A, B, remesh=False):
    """Compute the boolean union of two triangle meshes.

    Parameters
    ----------
    A : tuple[sequence[[float, float, foat], :class:`compas.geometry.Point`], sequence[[int, int, int]]]
        The vertices and faces of mesh A.
    B : tuple[sequence[[float, float, foat], :class:`compas.geometry.Point`], sequence[[int, int, int]]]
        The vertices and faces of mesh B.
    remesh : bool, optional
        If True, remesh the result.

    Returns
    -------
    tuple[list[[float, float, foat]], list[[int, int, int]]]
        The vertices and the faces of the boolean union.

    """
    return _boolean_operation(A, B, "UNION")


boolean_union_mesh_mesh.__plugin__ = True


@plugin(category="booleans", requires=["bpy"])
def boolean_difference_mesh_mesh(A, B, remesh=False):
    """Compute the boolean difference of two triangle meshes.

    Parameters
    ----------
    A : tuple[sequence[[float, float, foat], :class:`compas.geometry.Point`], sequence[[int, int, int]]]
        The vertices and faces of mesh A.
    B : tuple[sequence[[float, float, foat], :class:`compas.geometry.Point`], sequence[[int, int, int]]]
        The vertices and faces of mesh B.
    remesh : bool, optional
        If True, remesh the result.

    Returns
    -------
    tuple[list[[float, float, foat]], list[[int, int, int]]]
        The vertices and the faces of the boolean difference.

    """
    return _boolean_operation(A, B, "DIFFERENCE")


boolean_difference_mesh_mesh.__plugin__ = True


@plugin(category="booleans", requires=["bpy"])
def boolean_intersection_mesh_mesh(A, B, remesh=False):
    """Compute the boolean intersection of two triangle meshes.

    Parameters
    ----------
    A : tuple[sequence[[float, float, foat], :class:`compas.geometry.Point`], sequence[[int, int, int]]]
        The vertices and faces of mesh A.
    B : tuple[sequence[[float, float, foat], :class:`compas.geometry.Point`], sequence[[int, int, int]]]
        The vertices and faces of mesh B.
    remesh : bool, optional
        If True, remesh the result.

    Returns
    -------
    tuple[list[[float, float, foat]], list[[int, int, int]]]
        The vertices and the faces of the boolean intersection.

    """
    return _boolean_operation(A, B, "INTERSECT")


boolean_intersection_mesh_mesh.__plugin__ = True


def _boolean_operation(A, B, method):
    from compas_blender.conversions import vertices_and_faces_to_blender_mesh

    meshes = []
    objects = []
    evaluated = None
    try:
        for vertices, faces in (A, B):
            mesh = vertices_and_faces_to_blender_mesh(vertices, faces, name="COMPAS Boolean")
            meshes.append(mesh)
            obj = bpy.data.objects.new("COMPAS Boolean", mesh)
            objects.append(obj)
            bpy.context.scene.collection.objects.link(obj)
        first, second = objects
        modifier = first.modifiers.new(type="BOOLEAN", name=method)
        modifier.object = second
        modifier.operation = method
        graph = bpy.context.evaluated_depsgraph_get()
        graph.update()
        evaluated = first.evaluated_get(graph)
        result = evaluated.to_mesh()
        result.calc_loop_triangles()
        vertices = [list(vertex.co) for vertex in result.vertices]
        faces = [list(triangle.vertices) for triangle in result.loop_triangles]
        return vertices, faces
    finally:
        if evaluated is not None:
            evaluated.to_mesh_clear()
        for obj in objects:
            bpy.data.objects.remove(obj, do_unlink=True)
        for mesh in meshes:
            bpy.data.meshes.remove(mesh)
