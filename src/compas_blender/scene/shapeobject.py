from inspect import signature
from typing import Any
from typing import Optional

import bpy  # type: ignore

from compas.geometry import Shape
from compas.scene import GeometryObject
from compas_blender import conversions

from .sceneobject import BlenderSceneObject


class ShapeObject(BlenderSceneObject, GeometryObject):
    """Scene object for drawing capsule shapes in Blender.

    Parameters
    ----------
    v : int, optional
        The number of vertices in the u-direction of non-OCC geometries.
    u : int, optional
        The number of vertices in the v-direction of non-OCC geometries.
    **kwargs : dict, optional
        Additional keyword arguments.

    """

    def __init__(
        self,
        u: Optional[int] = 16,
        v: Optional[int] = 16,
        shade_smooth: bool = True,
        **kwargs: Any,
    ):
        super().__init__(**kwargs)
        self.geometry: Shape
        # Shapes no longer store a resolution; the scene object passes it to each conversion.
        self.u = u
        self.v = v
        self.shade_smooth = shade_smooth

    def draw(self) -> list[bpy.types.Object]:
        """Draw the cone associated with the scene object.

        Returns
        -------
        list[:blender:`bpy.types.Object`]
            The objects created in Blender.

        """
        parameters = signature(self.geometry.to_polygonal_surface).parameters
        resolution = {key: value for key, value in (("nu", self.u), ("nv", self.v)) if key in parameters and value is not None}
        vertices, faces = self.geometry.to_polygonal_surface(**resolution).to_vertices_and_faces()
        mesh = conversions.vertices_and_faces_to_blender_mesh(vertices, faces, name=self.geometry.name)
        if self.shade_smooth:
            mesh.shade_smooth()
        else:
            mesh.shade_flat()

        obj = self.create_object(mesh, name=self.geometry.name)
        self.update_object(obj, color=self.color, collection=self.collection, show_wire=self.show_wire)

        self._guids = [obj]
        return self.guids
