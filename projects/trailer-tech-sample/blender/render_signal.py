"""Original abstract shot for the AI-Studio technical sample.

This is a procedural scene, not a still from an existing film. Workbench is
used so the proof render stays inside the laptop GPU budget.
"""

from __future__ import annotations

import math
import os
from pathlib import Path

import bpy


def viewport_material(name: str, color: tuple[float, float, float], metallic: float, roughness: float):
    material = bpy.data.materials.new(name)
    material.diffuse_color = (*color, 1.0)
    for attribute, value in (("metallic", metallic), ("roughness", roughness)):
        if hasattr(material, attribute):
            setattr(material, attribute, value)
    return material


def assign(obj, material) -> None:
    if obj.data.materials:
        obj.data.materials[0] = material
    else:
        obj.data.materials.append(material)


def look_at(obj, target) -> None:
    constraint = obj.constraints.new("TRACK_TO")
    constraint.target = target
    constraint.track_axis = "TRACK_NEGATIVE_Z"
    constraint.up_axis = "UP_Y"


def main() -> None:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.render.engine = "BLENDER_WORKBENCH"
    scene.render.resolution_x = 1920
    scene.render.resolution_y = 1080
    scene.render.resolution_percentage = 100
    scene.render.fps = 24
    scene.frame_start = 1
    scene.frame_end = int(os.environ.get("AI_STUDIO_FRAME_END", "192"))
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    scene.render.image_settings.compression = 15
    scene.render.use_overwrite = True
    scene.render.film_transparent = False

    frames = Path(os.environ.get("AI_STUDIO_FRAMES", r"D:\AI-Studio\projects\trailer-tech-sample\frames"))
    frames.mkdir(parents=True, exist_ok=True)
    scene.render.filepath = str(frames / "frame_")

    shading = scene.display.shading
    shading.light = "STUDIO"
    shading.color_type = "MATERIAL"
    shading.show_shadows = True
    if hasattr(shading, "show_cavity"):
        shading.show_cavity = True
    scene.world = bpy.data.worlds.new("SignalWorld")
    scene.world.color = (0.012, 0.014, 0.018)

    stone = viewport_material("Stone", (0.16, 0.17, 0.18), 0.25, 0.42)
    bronze = viewport_material("Bronze", (0.62, 0.42, 0.18), 0.85, 0.28)
    ground_mat = viewport_material("Ground", (0.025, 0.028, 0.032), 0.05, 0.8)
    cold = viewport_material("Cold", (0.18, 0.32, 0.38), 0.15, 0.35)
    ember = viewport_material("Ember", (0.55, 0.24, 0.12), 0.1, 0.45)

    bpy.ops.mesh.primitive_plane_add(size=24, location=(0, 0, 0))
    ground = bpy.context.active_object
    assign(ground, ground_mat)

    bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0.78))
    monolith = bpy.context.active_object
    monolith.scale = (0.42, 0.14, 1.56)
    assign(monolith, stone)

    bpy.ops.mesh.primitive_torus_add(
        major_radius=1.85,
        minor_radius=0.035,
        major_segments=96,
        minor_segments=16,
        location=(0, 0, 1.35),
    )
    ring = bpy.context.active_object
    ring.rotation_euler = (math.radians(76), math.radians(8), 0)
    assign(ring, bronze)

    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.16, location=(-1.35, 0.4, 0.16))
    assign(bpy.context.active_object, cold)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.1, location=(1.15, -0.35, 0.1))
    assign(bpy.context.active_object, ember)

    target = bpy.data.objects.new("Target", None)
    scene.collection.objects.link(target)
    target.location = (0, 0, 1.25)

    camera_data = bpy.data.cameras.new("SignalCam")
    camera_data.lens = 35
    camera_data.sensor_width = 36
    camera_data.clip_start = 0.05
    camera_data.clip_end = 200
    camera = bpy.data.objects.new("SignalCam", camera_data)
    scene.collection.objects.link(camera)
    scene.camera = camera
    look_at(camera, target)

    start = scene.frame_start
    end = scene.frame_end
    for frame, amount in ((start, 0.0), (end, 1.0)):
        scene.frame_set(frame)
        angle = math.radians(-58 + 46 * amount)
        radius = 7.4 - 1.8 * amount
        camera.location = (
            math.sin(angle) * radius,
            -math.cos(angle) * radius,
            2.15 - 0.55 * amount,
        )
        camera.keyframe_insert(data_path="location", frame=frame)
        ring.rotation_euler[2] = math.radians(210 * amount)
        ring.keyframe_insert(data_path="rotation_euler", frame=frame)

    for obj in (camera, ring):
        action = obj.animation_data.action if obj.animation_data else None
        fcurves = getattr(action, "fcurves", None) if action else None
        if not fcurves:
            continue
        for fcurve in fcurves:
            for point in fcurve.keyframe_points:
                point.interpolation = "LINEAR"

    print(f"AI-STUDIO render engine={scene.render.engine} frames={start}-{end}")
    bpy.ops.render.render(animation=True)
    print("AI-STUDIO render complete")


if __name__ == "__main__":
    main()
