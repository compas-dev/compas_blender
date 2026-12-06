"""Behavior tests to run inside the CAD host against COMPAS 3."""

import compas.geometry as g
import pytest
from compas.datastructures import Graph
from compas.datastructures import Mesh
from compas.datastructures import VolMesh
from compas.scene import Scene

pytest.importorskip("bpy")


def specimens():
    points = [[0, 0, 0], [2, 0, 0], [2, 2, 0], [0, 2, 0]]
    return [
        g.Point(0, 0, 0),
        g.Vector(1, 0, 0),
        g.Frame.worldXY(),
        g.Plane.worldXY(),
        g.Line(points[0], points[1]),
        g.Polyline(points),
        g.Polygon(points),
        g.Pointcloud(points),
        g.Arc(1, 0, 1),
        g.Circle(1),
        g.Ellipse(2, 1),
        g.Bezier(points),
        g.LineCurve(points[0], points[1]),
        g.Hyperbola(2, 1),
        g.Parabola(1),
        g.Box(1),
        g.Sphere(1),
        g.Cone(1, 2),
        g.Cylinder(1, 2),
        g.Capsule(1, 2),
        g.Torus(2, 1),
        g.Polyhedron.from_platonicsolid(6),
        g.PolygonalSurface(points, [[0, 1, 2, 3]]),
        g.PlanarRegion(points),
        g.PlanarSurface(),
        g.SphericalSurface(1),
        g.CylindricalSurface(1),
        g.ConicalSurface(1, 2),
        g.ToroidalSurface(2, 1),
        Mesh.from_vertices_and_faces(points, [[0, 1, 2, 3]]),
        Graph.from_nodes_and_edges(points, [[0, 1], [1, 2]]),
        VolMesh.from_meshgrid(nx=1, ny=1, nz=1),
    ]


@pytest.mark.parametrize("item", specimens(), ids=lambda item: type(item).__name__)
def test_draw_compas3_geometry(item):
    before = item.__data__
    obj = Scene(context="Blender").add(item)
    drawn = []
    try:
        drawn = obj.draw()
        assert drawn
        import bpy

        for native in drawn:
            if isinstance(native.data, bpy.types.Mesh):
                assert len(native.data.vertices) > 0
                assert len(native.data.polygons) > 0
        assert item.__data__ == before
    finally:
        import bpy

        for native in drawn:
            data = native.data
            bpy.data.objects.remove(native, do_unlink=True)
            if data is not None and data.users == 0:
                if isinstance(data, bpy.types.Mesh):
                    bpy.data.meshes.remove(data)
                elif isinstance(data, bpy.types.Curve):
                    bpy.data.curves.remove(data)


@pytest.mark.parametrize("operation, expected", [("union", 1.671875), ("difference", 0.671875), ("intersection", 0.328125)])
def test_mesh_boolean_volume(operation, expected):
    first = g.Box(1).to_tessellation().to_vertices_and_triangles()
    second = g.Box(1, frame=g.Frame([0.5, 0.25, 0.125], [1, 0, 0], [0, 1, 0])).to_tessellation().to_vertices_and_triangles()
    vertices, faces = getattr(g, "boolean_" + operation + "_mesh_mesh")(A=first, B=second)
    assert all(len(face) == 3 for face in faces)
    assert Mesh.from_vertices_and_faces(vertices, faces).volume() == pytest.approx(expected)


def test_parent_transform_changes_are_visible_on_redraw():
    scene = Scene(context="Blender")
    parent = scene.add_group("parent")
    point = g.Point(0, 0, 0)
    obj = scene.add(point, parent=parent)
    for x in [2, 4]:
        parent.transformation = g.Translation.from_vector([x, 0, 0])
        drawn = []
        try:
            drawn = obj.draw()
            assert list(drawn[0].matrix_world.translation) == pytest.approx([x, 0, 0])
        finally:
            import bpy

            for native in drawn:
                if native.name in bpy.data.objects:
                    bpy.data.objects.remove(native, do_unlink=True)
    assert list(point) == [0, 0, 0]


def test_point_position_and_pointcloud_topology():
    import bpy
    from mathutils import Vector

    from compas_blender.conversions import pointcloud_to_blender

    point = g.Point(4, 5, 6)
    obj = Scene(context="Blender").add(point, transformation=g.Translation.from_vector([2, 0, 0]))
    drawn = []
    try:
        drawn = obj.draw()
        native = drawn[0]
        bounds = [native.matrix_world @ Vector(corner) for corner in native.bound_box]
        center = (min(v.x for v in bounds) + max(v.x for v in bounds)) / 2
        assert center == pytest.approx(6)
    finally:
        for native in drawn:
            data = native.data
            bpy.data.objects.remove(native, do_unlink=True)
            bpy.data.meshes.remove(data)
    cloud = g.Pointcloud([[0, 0, 0], [4, 0, 0]])
    mesh = pointcloud_to_blender(cloud, u=8, v=8)
    try:
        expected = g.Sphere(0.05).to_polygonal_surface(nu=8, nv=8).to_vertices_and_faces()
        assert len(mesh.vertices) == 2 * len(expected[0])
        assert len(mesh.polygons) == 2 * len(expected[1])
    finally:
        bpy.data.meshes.remove(mesh)


def test_core_brep_with_pip_provider():
    pytest.importorskip("OCP")
    import bpy

    item = g.Brep.from_box(g.Box(1))
    assert type(item) is g.Brep
    assert item.volume == pytest.approx(1)
    obj = Scene(context="Blender").add(item)
    drawn = []
    try:
        drawn = obj.draw()
        assert len(drawn[0].data.polygons) == 12
    finally:
        for native in drawn:
            data = native.data
            bpy.data.objects.remove(native, do_unlink=True)
            bpy.data.meshes.remove(data)


def test_mesh_boolean_accepts_numpy_buffers():
    import numpy as np

    first = g.Box(1).to_tessellation()
    second = g.Box(1, frame=g.Frame([0.5, 0.25, 0.125], [1, 0, 0], [0, 1, 0])).to_tessellation()
    A = (np.array(first.vertices, dtype=np.float32), np.array(first.triangles, dtype=np.int64))
    B = (np.array(second.vertices, dtype=np.float32), np.array(second.triangles, dtype=np.int64))
    vertices, faces = g.boolean_union_mesh_mesh(A, B)
    assert Mesh.from_vertices_and_faces(vertices, faces).volume() == pytest.approx(1.671875)


def test_scene_detects_the_blender_context():
    assert Scene().context == "Blender"
