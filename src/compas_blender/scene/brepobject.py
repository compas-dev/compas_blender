"""Brep visualization using its backend-provided tessellation."""

from compas.scene import GeometryObject

from compas_blender.conversions import mesh_to_blender

from .sceneobject import BlenderSceneObject


class BrepObject(BlenderSceneObject, GeometryObject):
    """Draw a Brep as a mesh; a tessellation backend must be installed."""

    def draw(self):
        """Create the tessellated Blender object."""
        mesh, _ = self.geometry.to_tesselation()
        data = mesh_to_blender(mesh)
        obj = self.create_object(data, name=self.geometry.name)
        self.update_object(obj, color=self.color, collection=self.collection)
        self._guids = [obj]
        return self.guids
