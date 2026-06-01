# SPDX-FileCopyrightText: 2005 Bob Holcomb
#                         2020 NRG Sille
#                         2026 Glauco Bacchi, Campbell Barton, Bob Holcomb, Richard Lärkäng, Damien McGinnes, Mark Stijnman, Sergey Savkin, Selene Bray-Hernandez, GreffMASTER
#
# SPDX-License-Identifier: MIT

"""
TrackMania Forever 3DS Export
"""

import bpy
from .export_tmf import ExportTMF

def menu_func_export(self, context):
    self.layout.operator(ExportTMF.bl_idname, text="TrackMania Forever (.3ds)")

def register():
    bpy.utils.register_class(ExportTMF)
    bpy.types.TOPBAR_MT_file_export.append(menu_func_export)

def unregister():
    bpy.utils.unregister_class(ExportTMF)
    bpy.types.TOPBAR_MT_file_export.remove(menu_func_export)

if __name__ == "__main__":
    register()