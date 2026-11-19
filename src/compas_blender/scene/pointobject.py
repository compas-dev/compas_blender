from typing import Optional

import bpy  # type: ignore
from compas.colors import Color
from compas.geometry import Sphere
from compas.scene import GeometryObject

from compas_blender import conversions

from .sceneobject import BlenderSceneObject


class PointObject(BlenderSceneObject, GeometryObject):
    """Scene object for drawing points in Blender."""

    def draw(
        self,
        color: Optional[Color] = None,
        collection: Optional[str] = None,
        radius: float = 0.01,
        u: int = 16,
        v: int = 16,
    ) -> list[bpy.types.Object]:
        """Draw the point.

        Parameters
        ----------
        color : tuple[float, float, float] | tuple[int, int, int] | :class:`compas.colors.Color`, optional
            Color of the point object.
        collection : str, optional
            The name of the Blender scene collection containing the created object(s).
        radius : float, optional
            Radius of the point object.
        u : int, optional
            Number of faces in the "u" direction.
        v : int, optional
            Number of faces in the "v" direction.

        Returns
        -------
        list[:blender:`bpy.types.Object`]

        """
        name = self.geometry.name
        color = Color.coerce(color) or self.color

        sphere = Sphere.from_point_and_radius(self.geometry, radius)
        vertices, faces = sphere.to_polygonal_surface(nu=u, nv=v).to_vertices_and_faces()
        mesh = conversions.vertices_and_faces_to_blender_mesh(vertices, faces, name=name)
        obj = self.create_object(mesh, name=name)
        self.update_object(obj, name=name, color=color, collection=collection)

        self._guids = [obj]
        return self.guids
