#!/usr/bin/env python3
"""nekozame for blender: recolours blender's own default theme (blender/default.xml).

generate.py calls build(). it writes themes/blender/nekozame.xml, a theme preset.

every color in the default theme is swapped by what it is:
- greys go to the nekozame surface colors by how light they are (text fields are deep,
  editors and headers are panel, panels and the 3d view are bg, buttons are raised,
  text is white)
- colors go to the pastel with the same hue; dark ones (node headers, strip colors,
  anything with white text on it) are the pastel mixed into deep, so text stays readable
- blender's blue for selected buttons is nekozame's selection purple, and its orange for
  selected things in the viewport is pink, like everywhere else in nekozame
- a few colors are set by name (OVERRIDES), like the text editor's syntax colors

to take a new blender's default theme:
blender --background --factory-startup --python blender/dump.py -- blender/default.xml
"""
import colorsys
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))


def rgb(h):
    h = h.lstrip("#")
    return [int(h[i:i + 2], 16) for i in (0, 2, 4)]


def hexc(c):
    return "#%02x%02x%02x" % tuple(max(0, min(255, round(v))) for v in c)


def mix(a, b, t):
    """a toward b by t."""
    return hexc([x + (y - x) * t for x, y in zip(rgb(a), rgb(b))])


def build(out, pal):
    c = {}
    for section in ("surface", "text", "accent"):
        c.update({k: v["hex"] for k, v in pal[section].items()})
    hot = mix(c["orchid"], c["deep"], 0.18)  # selected, a step under orchid (active)

    # blender's greys -> nekozame, by lightness. in between, the two nearest are mixed
    ramp = [(0x00, mix(c["deep"], "#000000", 0.45)), (0x1d, c["deep"]),  # text fields, dark lists
            (0x30, c["panel"]),                                          # editors, headers
            (0x3d, c["bg"]),                                             # panels, the 3d view
            (0x54, c["raised"]),                                         # buttons
            (0x99, c["linenum"]), (0xa6, c["dim"]),                      # dim text
            (0xcc, c["muted"]), (0xe6, c["fg"]), (0xff, c["fg"])]

    def grey(v):
        """a grey 0..255 to a nekozame surface or text color."""
        for (a, ca), (b, cb) in zip(ramp, ramp[1:]):
            if v <= b:
                return mix(ca, cb, (v - a) / (b - a))
        return c["fg"]

    def hue(h):
        """a default color to the pastel of its hue."""
        r, g, b = (x / 255 for x in rgb(h))
        hh, l, s = colorsys.rgb_to_hls(r, g, b)
        d = hh * 360
        if d < 15 or d >= 345:
            role = "error"
        elif d < 50:
            role = "orchid"      # blender's orange means selected; nekozame's is pink
        elif d < 70:
            role = "butter"
        elif d < 100:
            role = "green"
        elif d < 165:
            role = "mint"
        elif d < 200:
            role = "cyan"
        elif d < 250:
            role = "blue"
        elif d < 295:
            role = "violet"
        elif d < 325:
            role = "orchid"
        else:
            role = "rose"
        luma = 0.2126 * r + 0.7152 * g + 0.0722 * b
        if luma < 0.3:
            return mix(c[role], c["deep"], 0.6)
        if luma < 0.5:
            return mix(c[role], c["deep"], 0.35)
        return c[role]

    def swap(key, h):
        r, g, b = rgb(h)
        if max(r, g, b) - min(r, g, b) <= 24:  # a grey
            return grey((r + g + b) / 3)
        if h.lower() == "#4772b3":             # blender's selected-button blue
            return c["selection"]
        return hue(h)

    # by attribute name, whatever blender's default is (the first match per name)
    overrides = {
        "widget_text_cursor": c["orchid"], "cursor": c["orchid"], "link": c["blue"],
        "panel_active": c["orchid"], "playhead": c["orchid"], "frame_current": c["orchid"],
        "object_active": c["pink"], "active_object": c["pink"],
        "object_selected": hot, "selected_object": hot, "node_selected": hot,
        "vertex_select": c["orchid"], "edge_select": c["orchid"], "face_select": hot + "4d",
        "edge_mode_select": c["pink"], "face_mode_select": c["pink"],
        "editmesh_active": c["fg"] + "80",
        "selected_highlight": c["region"], "active_highlight": c["selection"],
        "selected_text": c["region"], "line_numbers": c["linenum"],
        "syntax_builtin": c["blue"], "syntax_symbols": c["lavender"], "syntax_special": c["cyan"],
        "syntax_reserved": c["violet"], "syntax_preprocessor": c["peach"],
        "syntax_string": c["mint"], "syntax_numbers": c["butter"], "syntax_comment": c["comment"],
        "line_input": c["fg"], "line_output": c["pink"], "line_info": c["mint"], "line_error": c["error"],
        "info_selected": c["selection"], "info_error": c["error"], "info_warning": c["butter"],
        "info_info": c["blue"], "info_operator": c["muted"], "info_property": c["cyan"],
        "error": c["error"], "warning": c["butter"], "info": c["blue"], "success": c["mint"],
        "axis_x": c["error"], "axis_y": c["green"], "axis_z": c["blue"], "axis_w": c["butter"],
        "gizmo_primary": c["butter"], "gizmo_secondary": c["cyan"], "gizmo_hi": c["fg"],
        "text_hi": c["fg"], "title": c["fg"], "panel_title": c["fg"], "panel_text": c["fg"],
    }

    src = open(os.path.join(HERE, "blender", "default.xml"), encoding="utf-8").read()

    def repl(m):
        key, h, alpha = m.group(1), "#" + m.group(2).lower(), m.group(3) or ""
        if key in overrides:
            new = overrides[key]
            if len(new) == 9:                  # an override with its own alpha
                return f'{key}="{new}"' if alpha else f'{key}="{new[:7]}"'
            return f'{key}="{new}{alpha}"'
        if h in ("#000000", "#ffffff") and alpha and alpha != "ff":
            return m.group(0)                  # see-through shadows and highlights stay
        return f'{key}="{swap(key, h)}{alpha}"'

    text = re.sub(r'(\w+)="#([0-9a-fA-F]{6})([0-9a-fA-F]{2})?"', repl, src)
    dst = os.path.join(out, "blender")
    os.makedirs(dst, exist_ok=True)
    open(os.path.join(dst, "nekozame.xml"), "w", encoding="utf-8").write(text)
