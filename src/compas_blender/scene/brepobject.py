"""Brep visualization using its backend-provided tessellation."""

from compas.scene import GeometryObject

from compas_blender.conversions import vertices_and_faces_to_blender_mesh

from .sceneobject import BlenderSceneObject


class BrepObject(BlenderSceneObject, GeometryObject):
    """Draw a Brep as a mesh; a tessellation backend must be installed."""

    def draw(self):
        """Create the tessellated Blender object."""
        vertices, faces = self.geometry.to_tessellation().to_vertices_and_triangles()
        data = vertices_and_faces_to_blender_mesh(vertices, faces, name=self.geometry.name)
        obj = self.create_object(data, name=self.geometry.name)
        self.update_object(obj, color=self.color, collection=self.collection)
        self._guids = [obj]
        return self.guids
