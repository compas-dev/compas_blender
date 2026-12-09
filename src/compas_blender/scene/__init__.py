"""
This package provides the ``"Blender"`` scene context for visualising COMPAS objects in Blender.
It registers ``draw`` and ``clear`` operations for the stable scene objects of
:mod:`compas.scene`. Drawing uses a transient Blender helper for the type of the item
of each scene object.

"""

from compas.datastructures import Graph
from compas.datastructures import Mesh
from compas.datastructures import VolMesh
from compas.geometry import Box
from compas.geometry import Brep
from compas.geometry import Capsule
from compas.geometry import Circle
from compas.geometry import Cone
from compas.geometry import Curve
from compas.geometry import Cylinder
from compas.geometry import Ellipse
from compas.geometry import Frame
from compas.geometry import Line
from compas.geometry import PlanarRegion
from compas.geometry import Plane
from compas.geometry import Point
from compas.geometry import Pointcloud
from compas.geometry import Polygon
from compas.geometry import PolygonalSurface
from compas.geometry import Polyhedron
from compas.geometry import Polyline
from compas.geometry import Sphere
from compas.geometry import Surface
from compas.geometry import Torus
from compas.geometry import Vector
import inspect

from compas.scene import SceneObject
from compas.scene import register_scene_context_detector
from compas.scene import register_scene_operation

import compas_blender
import compas_blender.objects

from .boxobject import BoxObject
from .brepobject import BrepObject
from .circleobject import CircleObject
from .curveobject import CurveObject
from .frameobject import FrameObject
from .graphobject import GraphObject
from .lineobject import LineObject
from .meshobject import MeshObject
from .planeobject import PlaneObject
from .pointcloudobject import PointcloudObject
from .pointobject import PointObject
from .polygonobject import PolygonObject
from .polyhedronobject import PolyhedronObject
from .polylineobject import PolylineObject
from .sceneobject import BlenderSceneObject
from .shapeobject import ShapeObject
from .surfaceobject import SurfaceObject
from .vectorobject import VectorObject
from .volmeshobject import VolMeshObject


HELPER_TYPES = {
    Brep: BrepObject,
    Box: BoxObject,
    Capsule: ShapeObject,
    Circle: CircleObject,
    Cone: ShapeObject,
    Curve: CurveObject,
    Cylinder: ShapeObject,
    Ellipse: CurveObject,
    Frame: FrameObject,
    Line: LineObject,
    Mesh: MeshObject,
    Graph: GraphObject,
    Plane: PlaneObject,
    Point: PointObject,
    Pointcloud: PointcloudObject,
    Polygon: PolygonObject,
    PlanarRegion: PolyhedronObject,
    PolygonalSurface: PolyhedronObject,
    Polyhedron: PolyhedronObject,
    Polyline: PolylineObject,
    Sphere: ShapeObject,
    Surface: SurfaceObject,
    Torus: ShapeObject,
    Vector: VectorObject,
    VolMesh: VolMeshObject,
}


def draw(scene, sceneobject, runtime):
    """Draw a scene object in the current Blender scene.

    Scene objects without an item, such as groups, draw nothing.

    Returns
    -------
    list[:blender:`bpy.types.Object`]
        The created Blender objects.

    Raises
    ------
    TypeError
        If Blender cannot draw the type of the item.

    """
    item = sceneobject.item
    if item is None:
        return []
    for item_type in inspect.getmro(type(item)):
        helper_type = HELPER_TYPES.get(item_type)
        if helper_type is not None:
            return helper_type(sceneobject).draw()
    raise TypeError("Blender cannot draw items of type {}.".format(type(item).__name__))


def clear(scene, sceneobject, runtime, resources):
    """Delete the Blender objects drawn for a scene object.

    Objects already deleted in Blender, for example by the user, are skipped.

    """
    compas_blender.objects.delete_objects([obj for obj in resources if _exists(obj)])


def _exists(obj):
    try:
        obj.name
    except ReferenceError:
        return False
    return True


def is_running():
    """Return whether code runs in Blender, which is the case whenever this context is registered."""
    return True


def register_scene_operations():
    """Register the draw and clear operations and the detector of the ``"Blender"`` context."""
    register_scene_operation("Blender", SceneObject, "draw", draw)
    register_scene_operation("Blender", SceneObject, "clear", clear)
    register_scene_context_detector("Blender", is_running)

__all__ = [
    "BoxObject",
    "BrepObject",
    "CircleObject",
    "CurveObject",
    "FrameObject",
    "GraphObject",
    "LineObject",
    "MeshObject",
    "PlaneObject",
    "PointcloudObject",
    "PointObject",
    "PolygonObject",
    "PolyhedronObject",
    "PolylineObject",
    "BlenderSceneObject",
    "ShapeObject",
    "SurfaceObject",
    "VectorObject",
    "VolMeshObject",
]
