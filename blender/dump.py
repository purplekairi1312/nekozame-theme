# writes Blender's own default theme as a preset file. blender.py recolours it.
# blender --background --factory-startup --python blender/dump.py -- blender/default.xml
import sys
import bpy
import _rna_xml as rna_xml

out = sys.argv[sys.argv.index("--") + 1]
rna_xml.xml_file_write(bpy.context, out, (("preferences.themes[0]", "Theme"),
                                          ("preferences.ui_styles[0]", "ThemeStyle")))
