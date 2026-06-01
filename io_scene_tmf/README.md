# TrackMania Forever 3DS Exporter

A Blender add-on for exporting 3DS models specifically optimized for TrackMania Forever.

## Features

- Export 3DS models compatible with TrackMania Forever
- Support for UV textures
- Vertex color and normal export (optional, breaks 3DS compatibility but useful for TMF)
- Export options:
  - Remove 12-character name limit
  - Export vertex normals
  - Export vertex colors
  - Export all UV layers
- Selection-only export
- Blender 5.1+ compatible

## Installation

1. Copy the `io_scene_tmf` folder to your Blender addons directory:
   - Usually: `~/config/blender/5.1/scripts/addons/` (Linux)
   - Or: `C:\Users\<username>\AppData\Roaming\Blender Foundation\Blender\5.1\scripts\addons\` (Windows)

2. Enable in Blender:
   - Edit → Preferences → Add-ons
   - Search for "TrackMania Forever"
   - Check the box to enable

## Usage

- File → Export → TrackMania Forever (.3ds)
- Use the export options to customize your export
- Select "Selection Only" to export only selected objects

## Based On

This addon is based on:
- The standard Blender 3DS exporter
- The original blender_export_tmf addon by Glauco Bacchi et al.
- Enhancements from GreffMASTER's fork

## License

GPL-2.0-or-later