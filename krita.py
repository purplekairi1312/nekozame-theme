#!/usr/bin/env python3
"""nekozame for krita: the window colors, and "nekozame oleo", a set for oil-style painting.

generate.py calls build(). it writes:
- themes/krita/nekozame.colors: krita reads kde color schemes, so it is the kde one
- themes/palettes/nekozame-oleo.gpl: every nekozame hue from deep shadow to light, for painting
  (the theme colors alone are all light pastels, so there is nothing to paint shadows with)
- themes/krita/nekozame-oleo.bundle: both palettes and ten oil brushes under the tag "nekozame oleo"
- themes/krita/templates/nekozame_oleo/: new-document templates, a white ground under sketch and paint layers

the brushes are krita's own default oil-type presets (CC0, by David Revoy and the krita
team), picked, renamed and numbered. they live in krita/presets/; to make them again from
an installed krita, run: ./krita.py /path/to/Krita_4_Default_Resources.bundle
"""
import hashlib
import io
import math
import os
import re
import struct
import sys
import zipfile
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
PRESETS = os.path.join(HERE, "krita", "presets")
TAG = "nekozame oleo"

# krita's default preset -> our name. the order is the order in the pop-up palette
PICKS = [
    ("i)_Wet_Paint", "Oleo 01 Wet Paint"),               # loads paint and smears what's under it
    ("i)_Wet_Bristles", "Oleo 02 Wet Bristles"),
    ("f)_Bristles-2_Flat_Rough", "Oleo 03 Flat Rough"),  # blocking in
    ("f)_Bristles-3_Large_Smooth", "Oleo 04 Large Smooth"),
    ("f)_Bristles-1_Details", "Oleo 05 Details"),
    ("i)_Wet_Paint_Details", "Oleo 06 Wet Details"),
    ("f)_Bristles-4_Glaze", "Oleo 07 Glaze"),            # thin see-through layers
    ("g)_Dry_Bristles", "Oleo 08 Dry Scumble"),          # broken dry paint over a dry layer
    ("i)_Wet_Knife", "Oleo 09 Palette Knife"),
    ("k)_Blender_Rake", "Oleo 10 Blender Rake"),         # blends with no new paint
]


# --- color: oklch, so every shade keeps its hue and stays colorful ---------------------

def hexc(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def to_lin(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def from_lin(c):
    return 12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055


def oklch(h):
    r, g, b = (to_lin(c) for c in hexc(h))
    l_ = (0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b) ** (1 / 3)
    m_ = (0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b) ** (1 / 3)
    s_ = (0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b) ** (1 / 3)
    L = 0.2104542553 * l_ + 0.7936177850 * m_ - 0.0040720468 * s_
    a = 1.9779984951 * l_ - 2.4285922050 * m_ + 0.4505937099 * s_
    bb = 0.0259040371 * l_ + 0.7827717662 * m_ - 0.8086757660 * s_
    return L, math.hypot(a, bb), math.atan2(bb, a)


def srgb(L, C, H):
    """linear-light-correct oklch -> sRGB floats; may fall outside 0..1."""
    a, b = C * math.cos(H), C * math.sin(H)
    l_ = (L + 0.3963377774 * a + 0.2158037573 * b) ** 3
    m_ = (L - 0.1055613458 * a - 0.0638541728 * b) ** 3
    s_ = (L - 0.0894841775 * a - 1.2914855480 * b) ** 3
    r = 4.0767416621 * l_ - 3.3077115913 * m_ + 0.2309699292 * s_
    g = -1.2684380046 * l_ + 2.6097574011 * m_ - 0.3413193965 * s_
    bl = -0.0041960863 * l_ - 0.7034186147 * m_ + 1.7076147010 * s_
    return r, g, bl


def in_gamut(rgb):
    return all(-1e-6 <= c <= 1 + 1e-6 for c in rgb)


def shade(L, C, H):
    """the color at lightness L, hue H, with chroma C or the most sRGB allows."""
    lo, hi = 0.0, C
    if not in_gamut(srgb(L, hi, H)):
        for _ in range(30):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if in_gamut(srgb(L, mid, H)) else (lo, mid)
        C = lo
    return tuple(round(min(1, max(0, from_lin(c))) * 255) for c in srgb(L, C, H))


# one row per hue: dark to light, the theme color itself in the row where it belongs
RAMPS = ["orchid", "rose", "peach", "butter", "green", "mint", "cyan", "blue", "violet"]
LIGHTNESS = [0.24, 0.33, 0.42, 0.51, 0.60, 0.69, 0.78, 0.87, 0.95]


def oleo_gpl(pal):
    every = {k: v for s in ("surface", "text", "accent") for k, v in pal[s].items()}
    lines = ["GIMP Palette", "Name: nekozame oleo", f"Columns: {len(LIGHTNESS)}",
             "# nekozame oleo, purplekairi1312: each nekozame hue from shadow to light, for painting"]

    def row(name, base, chroma):
        L0, C0, H = oklch(base)
        steps = LIGHTNESS[:]
        near = min(range(len(steps)), key=lambda i: abs(steps[i] - L0))
        for i, L in enumerate(steps):
            if i == near:   # the real theme color, untouched
                lines.append("%3d %3d %3d\t%s" % (*(round(c * 255) for c in hexc(base)), name))
            else:
                lines.append("%3d %3d %3d\t%s %d" % (*shade(L, chroma(L, C0), H), name, round(L * 100)))

    # the plum grays first: the background's hue, a little color, no flat gray
    row(every["bg"]["name"], every["bg"]["hex"], lambda L, C0: 0.05 * (1 - abs(L - 0.5)))
    # the pastels get richer the darker they go, so shadows aren't muddy
    for key in RAMPS:
        row(every[key]["name"], every[key]["hex"], lambda L, C0: max(C0, 0.15 * (1 - L) + 0.04))
    return "\n".join(lines) + "\n"


# --- png: chunks in and out ----------------------------------------------------------

def chunks(data):
    i = 8
    while i < len(data):
        n, = struct.unpack(">I", data[i:i + 4])
        yield data[i + 4:i + 8], data[i + 8:i + 8 + n]
        i += 12 + n


def chunk(t, d):
    return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))


def png(w, h, pixel):
    raw = b"".join(b"\x00" + b"".join(bytes(pixel(x, y)) for x in range(w)) for y in range(h))
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))


def rename_preset(data, name):
    """a .kpp is a png (the brush's icon) with the preset's xml in a 'preset' text chunk."""
    out = data[:8]
    for t, d in chunks(data):
        if t == b"zTXt" and d.startswith(b"preset\0"):
            xml = zlib.decompress(d[8:]).decode("utf-8")
            xml = re.sub(r'(<Preset\b[^>]*\bname=")[^"]*"', lambda m: m.group(1) + name + '"', xml, count=1)
            d = b"preset\0\0" + zlib.compress(xml.encode("utf-8"), 9)
        elif t == b"tEXt" and d.startswith(b"preset\0"):
            xml = d[7:].decode("latin-1")
            xml = re.sub(r'(<Preset\b[^>]*\bname=")[^"]*"', lambda m: m.group(1) + name + '"', xml, count=1)
            d = b"preset\0" + xml.encode("latin-1")
        out += chunk(t, d)
    return out


def import_presets(bundle):
    os.makedirs(PRESETS, exist_ok=True)
    with zipfile.ZipFile(bundle) as z:
        for src, name in PICKS:
            data = rename_preset(z.read(f"paintoppresets/{src}.kpp"), name)
            open(os.path.join(PRESETS, name.replace(" ", "_") + ".kpp"), "wb").write(data)
    print("imported", len(PICKS), "presets into", PRESETS)


# --- the bundle ------------------------------------------------------------------------

def build(out, pal):
    k = os.path.join(out, "krita")
    os.makedirs(k, exist_ok=True)
    colors = open(os.path.join(out, "kde", "nekozame.colors"), encoding="utf-8").read()
    open(os.path.join(k, "nekozame.colors"), "w", encoding="utf-8").write(
        colors.replace("for kde plasma", "for krita (the same as the kde one)", 1))

    oleo = oleo_gpl(pal)
    open(os.path.join(out, "palettes", "nekozame-oleo.gpl"), "w").write(oleo)

    files = [("palettes", "palettes/nekozame.gpl",
              open(os.path.join(out, "palettes", "nekozame.gpl"), "rb").read(), False),
             ("palettes", "palettes/nekozame-oleo.gpl", oleo.encode(), False)]
    for _, name in PICKS:
        fn = name.replace(" ", "_") + ".kpp"
        files.append(("paintoppresets", "paintoppresets/" + fn,
                      open(os.path.join(PRESETS, fn), "rb").read(), True))

    # the bundle's picture: the oleo palette, one band per hue
    rows = [tuple(map(int, line.split("\t")[0].split())) for line in oleo.splitlines()[4:]]
    n = len(LIGHTNESS)
    bands = [rows[i:i + n] for i in range(0, len(rows), n)]
    preview = png(256, 256, lambda x, y: bands[min(y * len(bands) // 256, len(bands) - 1)][x * n // 256])

    meta = f"""<?xml version="1.0" encoding="UTF-8"?>
<meta:meta>
 <meta:generator>nekozame-theme krita.py</meta:generator>
 <meta:bundle-version>1</meta:bundle-version>
 <dc:title>nekozame oleo</dc:title>
 <dc:author>purplekairi1312; brushes by David Revoy and the Krita team (CC0)</dc:author>
 <dc:description>The nekozame palettes and ten oil-painting brushes, tagged "{TAG}".</dc:description>
 <meta:initial-creator>purplekairi1312</meta:initial-creator>
 <dc:creator>purplekairi1312</dc:creator>
 <meta:creation-date>2026-12-11T00:00:00Z</meta:creation-date>
 <meta:dc-date>2026-12-11T00:00:00Z</meta:dc-date>
 <meta:meta-userdefined meta:name="email" meta:value=""/>
 <meta:meta-userdefined meta:name="license" meta:value="Palettes CC BY-NC-SA 4.0; brushes CC0"/>
 <meta:meta-userdefined meta:name="website" meta:value="https://github.com/purplekairi1312/nekozame-theme"/>
</meta:meta>
"""
    man = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<manifest:manifest xmlns:manifest="urn:oasis:names:tc:opendocument:xmlns:manifest:1.0" manifest:version="1.2">',
           ' <manifest:file-entry manifest:media-type="application/x-krita-resourcebundle" manifest:full-path="/"/>']
    for kind, path, data, tagged in files:
        md5 = hashlib.md5(data).hexdigest()
        entry = f' <manifest:file-entry manifest:media-type="{kind}" manifest:full-path="{path}" manifest:md5sum="{md5}"'
        if tagged:
            man += [entry + ">", "  <manifest:tags>", f"   <manifest:tag>{TAG}</manifest:tag>",
                    "  </manifest:tags>", " </manifest:file-entry>"]
        else:
            man.append(entry + "/>")
    man.append("</manifest:manifest>")

    # fixed dates, so a rebuild only changes the file when something in it changed
    def add(z, path, data, store=False):
        info = zipfile.ZipInfo(path, (2026, 12, 11, 0, 0, 0))
        info.compress_type = zipfile.ZIP_STORED if store else zipfile.ZIP_DEFLATED
        z.writestr(info, data)

    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        add(z, "mimetype", b"application/x-krita-resourcebundle", store=True)   # first, uncompressed
        add(z, "META-INF/manifest.xml", "\n".join(man) + "\n")
        add(z, "meta.xml", meta)
        add(z, "preview.png", preview)
        for _, path, data, _ in files:
            add(z, path, data)
    open(os.path.join(k, "nekozame-oleo.bundle"), "wb").write(buf.getvalue())
    templates(out, pal)


# --- templates: File -> New -> nekozame oleo -------------------------------------------

GROUND = (255, 255, 255)   # white; fill the Ground layer with a mid color to paint on a toned canvas
SIZES = [("Portrait 3-4", 3000, 4000, "template_DIN_A4_portrait"),
         ("Landscape 4-3", 4000, 3000, "template_ratio_43"),
         ("Square", 3500, 3500, "template_texture")]


def kra(name, w, h, ground):
    """a .kra is a zip. a layer with no tiles is all its 'default pixel', so the ground is 4 bytes."""
    empty = b"VERSION 2\nTILEWIDTH 64\nTILEHEIGHT 64\nPIXELSIZE 4\nDATA 0\n"
    layers = [("Paint", "layer3", b"\0\0\0\0", True),
              ("Sketch", "layer2", b"\0\0\0\0", False),
              ("Ground", "layer1", bytes((ground[2], ground[1], ground[0], 255)), False)]   # BGRA
    xml = "".join(
        f'   <layer name="{n}" filename="{f}" nodetype="paintlayer" colorspacename="RGBA" x="0" y="0" '
        f'opacity="{153 if n == "Sketch" else 255}" visible="1" locked="0" collapsed="0" compositeop="normal" '
        f'channelflags="1111" channellockflags="1111" selected="{"true" if sel else "false"}" '
        f'uuid="{{{"%08x" % (0x6e656b6f + i)}-0000-4000-8000-00000000000{i}}}"/>\n'
        for i, (n, f, _, sel) in enumerate(layers))
    maindoc = f"""<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE DOC PUBLIC '-//KDE//DTD krita 2.0//EN' 'http://www.calligra.org/DTD/krita-2.0.dtd'>
<DOC xmlns="http://www.calligra.org/DTD/krita" syntaxVersion="2" editor="Krita">
 <IMAGE name="oleo" mime="application/x-kra" width="{w}" height="{h}" x-res="300" y-res="300"
  colorspacename="RGBA" profile="sRGB-elle-V2-srgbtrc.icc" description="{name}">
  <layers>
{xml}  </layers>
  <compositions/>
 </IMAGE>
</DOC>
"""
    info = """<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE document-info PUBLIC '-//KDE//DTD document-info 1.1//EN' 'http://www.calligra.org/DTD/document-info-1.1.dtd'>
<document-info xmlns="http://www.calligra.org/DTD/document-info">
 <about><title>oleo</title></about>
 <author><full-name></full-name></author>
</document-info>
"""
    pw, ph = (256, round(256 * h / w)) if w >= h else (round(256 * w / h), 256)
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        def add(path, data, store=False):
            zi = zipfile.ZipInfo(path, (2026, 12, 11, 0, 0, 0))
            zi.compress_type = zipfile.ZIP_STORED if store else zipfile.ZIP_DEFLATED
            z.writestr(zi, data)
        add("mimetype", b"application/x-krita", store=True)
        add("maindoc.xml", maindoc)
        add("documentinfo.xml", info)
        add("preview.png", png(pw, ph, lambda x, y: ground))
        add("mergedimage.png", png(pw, ph, lambda x, y: ground))
        icc = open(os.path.join(HERE, "krita", "sRGB-elle-V2-srgbtrc.icc"), "rb").read()
        add("oleo/annotations/icc", icc)
        for _, f, px, _ in layers:
            add(f"oleo/layers/{f}", empty)
            add(f"oleo/layers/{f}.icc", icc)
            add(f"oleo/layers/{f}.defaultpixel", px)
    return buf.getvalue()


def templates(out, pal):
    ground = GROUND
    t = os.path.join(out, "krita", "templates", "nekozame_oleo")
    os.makedirs(os.path.join(t, ".source"), exist_ok=True)
    open(os.path.join(t, ".directory"), "w").write("[Desktop Entry]\nName=nekozame oleo\nX-KDE-DefaultTab=true\n")
    for name, w, h, icon in SIZES:
        fn = "Oleo_" + name.replace(" ", "_")
        open(os.path.join(t, ".source", fn + ".kra"), "wb").write(kra(name, w, h, ground))
        open(os.path.join(t, fn + ".desktop"), "w").write(
            f"[Desktop Entry]\nType=Link\nURL=.source/{fn}.kra\nIcon={icon}\n"
            f"Name=Oleo {name.replace('-', ':')} ({w}x{h}, 300 dpi)\n")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    import_presets(sys.argv[1])
