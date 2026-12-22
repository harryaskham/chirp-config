"""Blender 5: editable Chirp signal curves. No frame handlers, add-ons or Python drivers at playback.
blender -b --factory-startup -P visblender.py -- BUS_DIRECTORY OUT.blend [bars]
Or call attach() in an existing scene; bind custom properties via Copy as New Driver.
"""

import csv
import hashlib
import json
import sys
from pathlib import Path

import bpy


def curves(obj, channels):
    """Bulk bake dense keys, avoiding the quadratic cost of repeated keyframe_insert."""
    action = bpy.data.actions.new(obj.name + " | performance")
    slot = action.slots.new(id_type=obj.id_type, name=obj.name)
    anim = obj.animation_data_create()
    anim.action = action
    anim.action_slot = slot
    strip = action.layers.new("Chirp").strips.new(type="KEYFRAME")
    bag = strip.channelbags.new(slot)
    for (path, axis), values in channels.items():
        fc = bag.fcurves.new(data_path=path, index=axis)
        keys = fc.keyframe_points
        keys.add(len(values))
        keys.foreach_set("co", [x for pair in enumerate(values, 1) for x in pair])
        for pt in keys:
            pt.interpolation = "LINEAR"
        fc.update()


def attach(folder, bars=None, tracks=None, sound=True):
    """Add a new empty, never replace an artist's existing action. Return controller, rows, metadata."""
    folder = Path(folder).resolve()
    meta = json.loads((folder / "bus.json").read_text())
    if meta["schema"] != "chirp.bus/1":
        raise ValueError("unknown bus schema")
    if tracks is not None and not set(tracks) <= set(meta["events"]):
        raise KeyError(set(tracks) - set(meta["events"]))
    rows = []
    with (folder / "frames.csv").open() as f:
        for row in csv.DictReader(f):
            if bars is not None and float(row["bar"]) >= bars:
                break
            rows.append(
                {
                    k: float(v)
                    for k, v in row.items()
                    if tracks is None
                    or not k.startswith("track.")
                    or k[6:].rsplit(".", 1)[0] in tracks
                }
            )
    if not rows or (bars is None and len(rows) != meta["frames"]):
        raise ValueError("missing frames")
    scene = bpy.context.scene
    scene.render.fps = meta["fps"]
    scene.render.fps_base = 1
    scene.frame_start = 1
    scene.frame_end = len(rows)
    if sound:
        path = folder / "mix.wav"
        if hashlib.sha256(path.read_bytes()).hexdigest() != meta["audio_sha256"]:
            raise ValueError("mix does not match signal bake")
        strips = scene.sequence_editor_create().strips
        channel = max((s.channel for s in strips), default=0) + 1
        audio = strips.new_sound(meta["song"], str(path), channel, 1)
        audio.frame_final_end = len(rows) + 1
        scene.render.use_sequencer = (
            False  # render the actual camera, not an empty picture track
        )
        scene.sync_mode = "AUDIO_SYNC"
    obj = bpy.data.objects.new("CHIRP | " + meta["song"], None)
    obj.empty_display_size = 0.25
    scene.collection.objects.link(obj)
    obj["plan"] = meta["plan"]
    paths = {}
    for name in rows[0]:
        obj[name] = rows[0][name]
        paths[(f'["{bpy.utils.escape_identifier(name)}"]', 0)] = [r[name] for r in rows]
    curves(obj, paths)
    scene.frame_set(1)
    return obj, rows, meta


if __name__ == "__main__":
    bus, output, *span = sys.argv[sys.argv.index("--") + 1 :]
    control, _, _ = attach(bus, float(span[0]) if span else None)
    bpy.context.view_layer.objects.active = control
    bpy.ops.wm.save_as_mainfile(filepath=str(Path(output).resolve()))
