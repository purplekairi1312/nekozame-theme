# nekozame for Krita

Built by `krita.py`:

- `nekozame.colors`: Krita's windows in nekozame
- `nekozame-oleo.bundle`: the palettes and ten brushes for oil-style painting
- `templates/nekozame_oleo/`: new-document templates for oil painting

## Install

- Colors: copy `nekozame.colors` to Krita's `color-schemes/` folder, then Settings → Themes → nekozame
- Bundle: Settings → Manage Resources → Import Resources → pick `nekozame-oleo.bundle`
- Templates: copy the `nekozame_oleo` folder (with its hidden `.source` folder) to Krita's `templates/` folder; they show up in File → New

Krita's folder is `~/Library/Application Support/krita/` on macOS, `~/.local/share/krita/` on GNU/Linux and `%APPDATA%\krita\` on Windows.

## The oleo set

Palettes:

- `nekozame`: the theme colors
- `nekozame oleo`: every nekozame hue from deep shadow to light, nine steps each. The theme colors are all light pastels, so this is what you paint shadows and midtones with. The real theme color sits in each row where its lightness puts it; the peach row gives the browns

Brushes, tag "nekozame oleo". They are Krita's own default oil-type brushes (CC0, by David Revoy and the Krita team), picked and numbered in the order you'd use them:

1. Wet Paint: loads paint and drags what's under it, the main brush
2. Wet Bristles
3. Flat Rough: blocking in big shapes
4. Large Smooth
5. Details
6. Wet Details
7. Glaze: thin see-through layers over dry paint
8. Dry Scumble: broken dry paint over a layer
9. Palette Knife
10. Blender Rake: blends without adding paint

Settings worth changing:

- Right-click pop-up palette: Settings → Configure Krita → General → pop-up palette tag "nekozame oleo", so the ten brushes are one click away
- Pressure: Settings → Configure Krita → Tablet Settings. A curve that starts low (about `0,0;0.3,0.15;0.75,0.7;1,1;`) keeps light strokes thin for glazing and needs a firm press for full paint

Templates (portrait 3:4, landscape 4:3 and square, 300 dpi, 8-bit sRGB), each with three layers:

- Ground: white. To paint on a toned canvas like oil painters do (an imprimatura), fill it with a mid color from the oleo palette, so lights and darks both show from the start
- Sketch: at 60% opacity, for the drawing under the paint
- Paint: picked when the document opens

8-bit sRGB is what the oleo brushes are made for; Krita's own default for new documents may be different. The templates carry Krita's sRGB profile, `krita/sRGB-elle-V2-srgbtrc.icc` (by Elle Stone, CC BY-SA 3.0).

## Huion Inspiroy

On macOS the Huion driver is needed for the buttons and pressure: get it from huion.com, then allow it under System Settings → Privacy & Security → Accessibility and Input Monitoring. In the driver, pick Krita as the app and set:

Pen:

- Lower button: right click (the pop-up palette with the oleo brushes and a color wheel)
- Upper button: middle click (move the canvas)

Express keys, top to bottom (keep the first six on a 6-key tablet):

1. `Cmd Z`: undo
2. `Cmd Shift Z`: redo
3. `E`: eraser on/off for the current brush
4. `Shift` (hold): drag on the canvas to resize the brush
5. `Cmd` (hold): click to sample a color from the canvas, the way you mix oils
6. `Space` (hold): move the canvas
7. `M`: mirror the view, to check the drawing
8. `/`: back to the last brush
9. `[`: smaller brush
10. `]`: bigger brush
11. `Shift Space` (hold): rotate the canvas
12. `5`: reset rotation
