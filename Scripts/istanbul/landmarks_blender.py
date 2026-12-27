"""Create an original, detailed first-pass Istanbul landmark set in Blender 5.2 LTS.

Run from the repository root:
  blender --background --factory-startup --python-exit-code 1 -P Scripts/istanbul/landmarks_blender.py

The script creates editable source geometry only. It does not download or embed third-party assets.
All dimensions are approximate visual references, not survey-grade architectural data.
"""
import bpy
import math
from mathutils import Vector

COLLECTION_NAME = "ISTANBUL_LANDMARKS"
COLLECTION = None


def material(name, color, roughness=0.72, metallic=0.0):
    mat = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1.0)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = (*color, 1.0)
        bsdf.inputs["Roughness"].default_value = roughness
        bsdf.inputs["Metallic"].default_value = metallic
    return mat


STONE = material("IST_Marmara_Limestone", (0.48, 0.43, 0.35), 0.86)
AGED_STONE = material("IST_Aged_Stone", (0.31, 0.29, 0.25), 0.9)
ROOF = material("IST_Weathered_Copper", (0.12, 0.22, 0.20), 0.55, 0.28)
GLASS = material("IST_Dark_Window_Glass", (0.035, 0.055, 0.065), 0.24, 0.12)
WOOD = material("IST_Dark_Wood", (0.12, 0.075, 0.045), 0.78)
GROUND = material("IST_Landmark_Base", (0.20, 0.19, 0.17), 0.95)


def link_object(obj, name, mat=None, bevel=0.0):
    obj.name = name
    for collection in list(obj.users_collection):
        collection.objects.unlink(obj)
    COLLECTION.objects.link(obj)
    if mat:
        obj.data.materials.append(mat)
    if bevel and obj.type == "MESH":
        mod = obj.modifiers.new("Soft_worn_edges", "BEVEL")
        mod.width = bevel
        mod.segments = 2
        obj.modifiers.new("Weighted_corner_normals", "WEIGHTED_NORMAL")
    return obj


def cylinder(name, loc, radius, depth, mat, vertices=48, bevel=0.04):
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radius,
        depth=depth, location=loc)
    return link_object(bpy.context.object, name, mat, bevel)


def cone(name, loc, radius1, radius2, depth, mat, vertices=48):
    bpy.ops.mesh.primitive_cone_add(vertices=vertices, radius1=radius1,
        radius2=radius2, depth=depth, location=loc)
    return link_object(bpy.context.object, name, mat, 0.025)


def cube(name, loc, scale, mat, bevel=0.035):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    obj = bpy.context.object
    obj.dimensions = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return link_object(obj, name, mat, bevel)


def torus(name, loc, major, minor, mat):
    bpy.ops.mesh.primitive_torus_add(major_radius=major, minor_radius=minor,
        major_segments=64, minor_segments=12, location=loc)
    return link_object(bpy.context.object, name, mat)


def window(name, loc, width, height, rotation=0.0):
    obj = cube(name, loc, (0.10, width, height), GLASS, 0.012)
    obj.rotation_euler[2] = rotation
    return obj


def make_galata(origin):
    x, y, z = origin
    cylinder("Galata_Foundation", (x, y, z + 0.35), 8.0, 0.7, GROUND, 64)
    cylinder("Galata_Lower_Masonry", (x, y, z + 8.0), 5.3, 15.0, STONE, 64)
    cylinder("Galata_Main_Shaft", (x, y, z + 25.0), 4.45, 19.0, AGED_STONE, 64)
    cylinder("Galata_Upper_Crown", (x, y, z + 36.0), 5.0, 3.2, STONE, 64)
    for level, radius in ((1.2, 5.25), (15.5, 4.65), (34.6, 4.9), (38.0, 4.7)):
        torus("Galata_Stone_Cornice", (x, y, z + level), radius, 0.16, AGED_STONE)
    # Repeated inset openings around the cylindrical facade.
    for level, radius, count, width, height in (
        (5.0, 5.28, 16, 0.62, 1.65), (11.0, 5.28, 16, 0.62, 1.65),
        (21.0, 4.48, 18, 0.56, 1.55), (28.0, 4.48, 18, 0.56, 1.55),
        (35.7, 5.02, 16, 0.58, 1.25)):
        for i in range(count):
            a = 2 * math.pi * i / count
            px = x + math.cos(a) * radius
            py = y + math.sin(a) * radius
            obj = window("Galata_Arched_Window", (px, py, z + level), width, height, a)
    cone("Galata_Conical_Roof", (x, y, z + 41.0), 4.25, 0.35, 6.0, ROOF)
    cylinder("Galata_Roof_Collar", (x, y, z + 38.5), 4.35, 0.35, ROOF)
    cone("Galata_Finial", (x, y, z + 44.5), 0.35, 0.0, 1.4, ROOF, 24)


def make_maiden_tower(origin):
    x, y, z = origin
    cylinder("Maiden_Islet_Base", (x, y, z + 0.5), 10.0, 1.0, GROUND, 64)
    cylinder("Maiden_Stone_Podium", (x, y, z + 3.0), 5.6, 4.0, AGED_STONE, 48)
    cylinder("Maiden_Tower_Body", (x, y, z + 8.2), 4.4, 7.0, STONE, 48)
    cylinder("Maiden_Upper_Storey", (x, y, z + 13.0), 4.9, 3.0, STONE, 48)
    for h, r in ((4.9, 4.55), (11.9, 4.8), (14.7, 4.7)):
        torus("Maiden_Tower_Cornice", (x, y, z + h), r, 0.14, AGED_STONE)
    for level, radius, count in ((7.2, 4.43, 12), (13.1, 4.94, 12)):
        for i in range(count):
            a = 2 * math.pi * i / count
            window("Maiden_Tower_Window",
                (x + math.cos(a) * radius, y + math.sin(a) * radius,
                 z + level), 0.55, 1.15, a)
    cone("Maiden_Tower_Roof", (x, y, z + 16.2), 4.2, 0.2, 3.8, ROOF)
    cylinder("Maiden_Roof_Eave", (x, y, z + 14.5), 4.3, 0.22, ROOF)


def make_mosque(origin):
    x, y, z = origin
    cube("Mosque_Main_Prayer_Hall", (x, y, z + 5.0), (24.0, 18.0, 10.0), STONE, 0.18)
    # Central dome and cascading half-domes.
    cylinder("Mosque_Drum", (x, y, z + 10.6), 6.5, 2.0, AGED_STONE, 64)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=24,
        radius=1, location=(x, y, z + 13.0))
    dome = bpy.context.object
    dome.scale = (6.5, 6.5, 4.0)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    link_object(dome, "Mosque_Central_Dome", ROOF)
    for dx, dy in ((-7, 0), (7, 0), (0, -5.5), (0, 5.5)):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=48, ring_count=18,
            radius=1, location=(x + dx, y + dy, z + 10.4))
        obj = bpy.context.object
        obj.scale = (3.2, 3.2, 2.0)
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        link_object(obj, "Mosque_Semi_Dome", ROOF)
    # Two minarets with balconies and pointed caps.
    for side in (-1, 1):
        mx = x + side * 13.0
        cylinder("Mosque_Minaret_Shaft", (mx, y - 7.0, z + 12.0),
                 0.72, 24.0, STONE, 32, 0.025)
        for h in (8.0, 16.0, 22.5):
            torus("Mosque_Minaret_Balcony", (mx, y - 7.0, z + h),
                  1.05, 0.10, AGED_STONE)
        cone("Mosque_Minaret_Spire", (mx, y - 7.0, z + 25.0),
             0.72, 0.02, 4.0, ROOF, 32)
    # Facade bays and entrance details.
    for side in (-1, 1):
        for i in range(5):
            px = x + (i - 2) * 3.6
            window("Mosque_Facade_Window", (px, y - 9.12, z + 5.6),
                   0.9, 2.2)
    cube("Mosque_Main_Entrance", (x, y - 9.25, z + 2.4),
         (3.2, 0.25, 4.8), WOOD, 0.06)


def main():
    global COLLECTION
    existing = bpy.data.collections.get(COLLECTION_NAME)
    if existing:
        for obj in list(existing.objects):
            bpy.data.objects.remove(obj, do_unlink=True)
        COLLECTION = existing
    else:
        COLLECTION = bpy.data.collections.new(COLLECTION_NAME)
        bpy.context.scene.collection.children.link(COLLECTION)
    make_galata((0.0, 0.0, 0.0))
    make_maiden_tower((55.0, 0.0, 0.0))
    make_mosque((110.0, 0.0, 0.0))
    # Organize selection and leave the scene ready for visual inspection.
    bpy.ops.object.select_all(action="DESELECT")
    bpy.context.scene.unit_settings.system = "METRIC"
    print("ISTANBUL LANDMARKS: generated Galata, Maiden's Tower and mosque study.")


if __name__ == "__main__":
    main()
