# nekozame-theme

Soft violet-gray with pastel pink, baby blue, mint, lemon and lilac. The theme of [nekozame os](https://github.com/purplekairi1312/nekozame-os).

<!-- palette -->
| | Name | Hex | Used for |
|---|---|---|---|
| <img src="https://raw.githubusercontent.com/purplekairi1312/nekozame-theme/main/assets/bg.png" width="20" height="20" alt=""> | Crowning | `#5a4f6e` | background |
| <img src="https://raw.githubusercontent.com/purplekairi1312/nekozame-theme/main/assets/panel.png" width="20" height="20" alt=""> | Roman Purple | `#4f4562` | sidebars, popups, title bars |
| <img src="https://raw.githubusercontent.com/purplekairi1312/nekozame-theme/main/assets/deep.png" width="20" height="20" alt=""> | Purple Velvet | `#433a55` | borders, terminal black, text on pink |
| <img src="https://raw.githubusercontent.com/purplekairi1312/nekozame-theme/main/assets/raised.png" width="20" height="20" alt=""> | Napa Winery | `#685c7f` | raised elements, inactive tabs |
| <img src="https://raw.githubusercontent.com/purplekairi1312/nekozame-theme/main/assets/selection.png" width="20" height="20" alt=""> | Grape Parfait | `#8a76a8` | selected items |
| <img src="https://raw.githubusercontent.com/purplekairi1312/nekozame-theme/main/assets/region.png" width="20" height="20" alt=""> | Queen’s | `#7c6a9a` | selected text in editors |
| <img src="https://raw.githubusercontent.com/purplekairi1312/nekozame-theme/main/assets/linenum.png" width="20" height="20" alt=""> | Lush Mauve | `#a094b8` | line numbers |
| <img src="https://raw.githubusercontent.com/purplekairi1312/nekozame-theme/main/assets/dim.png" width="20" height="20" alt=""> | Wisteria-Wise | `#b3a7cb` | disabled and inactive text |
| <img src="https://raw.githubusercontent.com/purplekairi1312/nekozame-theme/main/assets/fg.png" width="20" height="20" alt=""> | White | `#ffffff` | text |
| <img src="https://raw.githubusercontent.com/purplekairi1312/nekozame-theme/main/assets/pinktext.png" width="20" height="20" alt=""> | Sweet Sachet | `#ffd9ef` | pink text (terminals) |
| <img src="https://raw.githubusercontent.com/purplekairi1312/nekozame-theme/main/assets/muted.png" width="20" height="20" alt=""> | Lingering Lilac | `#e8def5` | secondary text |
| <img src="https://raw.githubusercontent.com/purplekairi1312/nekozame-theme/main/assets/comment.png" width="20" height="20" alt=""> | Italian Fitch | `#d8cdec` | code comments |
| <img src="https://raw.githubusercontent.com/purplekairi1312/nekozame-theme/main/assets/softwhite.png" width="20" height="20" alt=""> | Cold Snow | `#fff4fa` | light page background in browsers |
| <img src="https://raw.githubusercontent.com/purplekairi1312/nekozame-theme/main/assets/lavender.png" width="20" height="20" alt=""> | Minute Mauve | `#f1e6ff` | operators, variables |
| <img src="https://raw.githubusercontent.com/purplekairi1312/nekozame-theme/main/assets/orchid.png" width="20" height="20" alt=""> | Pretty in Pink | `#ffc0e5` | main accent: cursor, focus, titles |
| <img src="https://raw.githubusercontent.com/purplekairi1312/nekozame-theme/main/assets/pink.png" width="20" height="20" alt=""> | Little Smile | `#ffd4ee` | soft accent, headings |
| <img src="https://raw.githubusercontent.com/purplekairi1312/nekozame-theme/main/assets/rose.png" width="20" height="20" alt=""> | Garden Glory | `#ffc0d2` | warm accent |
| <img src="https://raw.githubusercontent.com/purplekairi1312/nekozame-theme/main/assets/link.png" width="20" height="20" alt=""> | Rosy Maple Moth | `#ffc6ea` | links |
| <img src="https://raw.githubusercontent.com/purplekairi1312/nekozame-theme/main/assets/error.png" width="20" height="20" alt=""> | Baby Pink | `#ffb3c8` | errors |
| <img src="https://raw.githubusercontent.com/purplekairi1312/nekozame-theme/main/assets/border.png" width="20" height="20" alt=""> | Classic Rose | `#ffd1ec` | focused borders, dividers |
| <img src="https://raw.githubusercontent.com/purplekairi1312/nekozame-theme/main/assets/violet.png" width="20" height="20" alt=""> | Lens Flare Pink | `#e3ccff` | keywords |
| <img src="https://raw.githubusercontent.com/purplekairi1312/nekozame-theme/main/assets/blue.png" width="20" height="20" alt=""> | Arctic Paradise | `#b8e4ff` | functions, info |
| <img src="https://raw.githubusercontent.com/purplekairi1312/nekozame-theme/main/assets/cyan.png" width="20" height="20" alt=""> | Ice Citadel | `#b8f5f2` | types, special |
| <img src="https://raw.githubusercontent.com/purplekairi1312/nekozame-theme/main/assets/mint.png" width="20" height="20" alt=""> | Out of Blue | `#c8f7dc` | strings, success |
| <img src="https://raw.githubusercontent.com/purplekairi1312/nekozame-theme/main/assets/green.png" width="20" height="20" alt=""> | Chicon | `#dcf8bc` | additions |
| <img src="https://raw.githubusercontent.com/purplekairi1312/nekozame-theme/main/assets/butter.png" width="20" height="20" alt=""> | Thunderbolt | `#fff1b0` | warnings, numbers |
| <img src="https://raw.githubusercontent.com/purplekairi1312/nekozame-theme/main/assets/peach.png" width="20" height="20" alt=""> | Peachy Bon-Bon | `#ffd2b8` | constants |
<!-- /palette -->

All of it is in [`palette.toml`](palette.toml).

## Install

Everything is in [`themes/`](themes).

| App | File | Where |
|---|---|---|
| Doom Emacs | [`emacs/nekozame-theme.el`](themes/emacs/nekozame-theme.el) | `~/.config/doom/themes/`, then `(setq doom-theme 'nekozame)` |
| Ghostty | [`ghostty/nekozame`](themes/ghostty/nekozame) | `~/.config/ghostty/themes/`, then `theme = nekozame` |
| KDE Plasma | [`kde/nekozame.colors`](themes/kde/nekozame.colors) | `~/.local/share/color-schemes/`, then System Settings → Colors |
| GTK 3 and 4 (libadwaita) apps | [`gtk/gtk-3.0/gtk.css`](themes/gtk/gtk-3.0/gtk.css), [`gtk/gtk-4.0/gtk.css`](themes/gtk/gtk-4.0/gtk.css) | `~/.config/gtk-3.0/` and `~/.config/gtk-4.0/`, with the dark style on (`gsettings set org.gnome.desktop.interface color-scheme prefer-dark`); for GTK 3, the adw-gtk3-dark theme takes all of it |
| Qt apps (Kvantum) | [`kvantum/nekozame/`](themes/kvantum/nekozame/) | `~/.config/Kvantum/`, then `kvantummanager --set nekozame` and Kvantum as the Qt style |
| Qt apps outside KDE (qt6ct, qt5ct) | [`qt/nekozame.conf`](themes/qt/nekozame.conf) | `~/.config/qt6ct/colors/` (and `qt5ct/colors/`), then pick it in qt6ct |
| yazi | [`yazi/theme.toml`](themes/yazi/theme.toml) | `~/.config/yazi/theme.toml` |
| Tauon Music Box | [`tauon/nekozame.ttheme`](themes/tauon/nekozame.ttheme) | Tauon's `theme/` folder (see the file), then pick it in Tauon's settings |
| KDE Plasma style (panel, popups, tooltips, task manager) | [`plasma/nekozame/`](themes/plasma/nekozame/) | `~/.local/share/plasma/desktoptheme/`, then System Settings → Plasma Style |
| KDE window decorations (round, mac-style buttons) | [`aurorae/nekozame/`](themes/aurorae/nekozame/) | `~/.local/share/aurorae/themes/`, then System Settings → Window Decorations; buttons on the left: close, minimize, maximize |
| The pointer (the trans flag, glossy like the bubble) | [`cursors/nekozame/`](themes/cursors/nekozame/) | `~/.local/share/icons/nekozame-cursors/`, then pick it under Pointers / cursor theme |
| Steam (Game Mode, Big Picture, its menus, the desktop client) | [`steam/nekozame.css`](themes/steam/nekozame.css) and [`steam/nekozame.js`](themes/steam/nekozame.js) (it swaps the colours Steam sets itself, like Dark Reader) | nekozame os applies both by itself; elsewhere, the CSS Loader version below has the CSS part |
| Steam through CSS Loader (Decky) | [`css-loader/nekozame/`](themes/css-loader/nekozame/) | copy the folder to `~/homebrew/themes/`, then Refresh in CSS Loader |
| Konsole | [`konsole/nekozame.colorscheme`](themes/konsole/nekozame.colorscheme) | `~/.local/share/konsole/` |
| VS Code | [`vscode/`](themes/vscode/) | copy the folder to `~/.vscode/extensions/purplekairi1312.nekozame-1.0.0` |
| btop | [`btop/nekozame.theme`](themes/btop/nekozame.theme) | `~/.config/btop/themes/`, then `color_theme = "nekozame"` |
| cava | [`cava/config`](themes/cava/config) | `~/.config/cava/config`, or `cava -p` it |
| tmux | [`tmux/nekozame.conf`](themes/tmux/nekozame.conf) | `source-file` it from your tmux.conf |
| Starship | [`starship/starship.toml`](themes/starship/starship.toml) | `~/.config/starship.toml` (a full prompt config) |
| tracker (the satellite map in the terminal) | [`tracker/config.toml`](themes/tracker/config.toml) | `~/.config/tracker/config.toml`, or copy its `[world_map]` part into yours |
| OpenWebRX+ (the page and the waterfall) | [`openwebrx/nekozame/`](themes/openwebrx/nekozame/) | copy the folder to `htdocs/plugins/receiver/` (on Debian, `/usr/lib/python3/dist-packages/htdocs/plugins/receiver/`) and add `Plugins.load("nekozame");` to `init.js` there; it becomes the default, and each browser can still pick another theme |
| Zen Browser | [`zen/userChrome.css`](themes/zen/userChrome.css), [`zen/userContent.css`](themes/zen/userContent.css) (links on pages Dark Reader darkens, GitHub and YouTube in nekozame) | `chrome/` in your profile, with `toolkit.legacyUserProfileCustomizations.stylesheets` on |
| DankMaterialShell | [`dms/nekozame.json`](themes/dms/nekozame.json) | Settings → Theme & Colors → Custom, or `"currentThemeName": "custom"` and `"customThemeFile"` in `~/.config/dms/settings.json` |
| Discord | [`discord/nekozame.theme.css`](themes/discord/nekozame.theme.css) | Vencord's themes folder |
| Heroic Games Launcher | [`heroic/nekozame.css`](themes/heroic/nekozame.css) | Heroic's custom themes folder (Settings → Accessibility → Custom Themes Path), then pick it under Select Theme |
| Prism Launcher | [`prism/nekozame/`](themes/prism/nekozame/) | copy the folder to Prism's `themes/` folder (macOS: `~/Library/Application Support/PrismLauncher/themes/`, GNU/Linux: `~/.local/share/PrismLauncher/themes/`), then pick nekozame under Theme in Prism's settings |
| qBittorrent (the app and the web page) | [`qbittorrent/desktop/`](themes/qbittorrent/desktop/), [`qbittorrent/webui/`](themes/qbittorrent/webui/) | the app: copy `desktop/` somewhere, then Options → Behavior → Use custom UI Theme and pick its `config.json`. The web page: `webui/install <folder> <qBittorrent version>` builds a nekozame copy of the page, then Options → WebUI → Use alternative WebUI → that folder; run it again after a qBittorrent update |
| slskd (the web page) | [`slskd/`](themes/slskd/) | `slskd/install <slskd's wwwroot folder>` adds the colors to slskd's page (its dark mode). With a container: `slskd/install --from-image ghcr.io/slskd/slskd:<version> <folder>` makes a themed copy of the page, then mount that folder over `/slskd/wwwroot`. Run it again after a slskd update; `slskd/install --remove <wwwroot>` undoes it |
| Dark Reader | [`darkreader/nekozame.json`](themes/darkreader/nekozame.json) (off on GitHub and YouTube, which have their own) | Dark Reader → Settings → Advanced → Import Settings |
| YouTube | [`improvedtube/nekozame.json`](themes/improvedtube/nekozame.json), for [ImprovedTube](https://github.com/code-charity/youtube)'s custom theme | ImprovedTube → Settings → Backup & reset → Import settings (only changes the theme) |
| Bitwig Studio | [`bitwig/nekozame.bte`](themes/bitwig/nekozame.bte) | load it with the [Bitwig Theme Editor](https://github.com/Berikai/bitwig-theme-editor): see [its readme](themes/bitwig/README.md) |
| Blender | [`blender/nekozame.xml`](themes/blender/nekozame.xml) | `~/.config/blender/<version>/scripts/presets/interface_theme/` (on macOS `~/Library/Application Support/Blender/<version>/...`), then Preferences → Themes → pick nekozame from the presets menu |
| Godot (the editor) | [`godot/nekozame.tet`](themes/godot/nekozame.tet) for the script editor | Godot's `text_editor_themes/` folder, then Editor Settings → Text Editor → Theme → Color Theme: nekozame. For the rest of the editor: Interface → Theme → Color Preset: Custom, Base Color `#5a4f6e`, Accent Color `#ffc0e5`, Contrast 0.25 |
| Krita (windows, palettes, oil brushes) | [`krita/nekozame.colors`](themes/krita/nekozame.colors), [`krita/nekozame-oleo.bundle`](themes/krita/nekozame-oleo.bundle) | see [its readme](themes/krita/README.md) |
| GIMP, Aseprite | [`palettes/nekozame.gpl`](themes/palettes/nekozame.gpl), [`palettes/nekozame-oleo.gpl`](themes/palettes/nekozame-oleo.gpl) (shadow-to-light shades for painting) | the app's palettes folder |

## Changing colors

Edit [`palette.toml`](palette.toml), run `./name-colors.py` if you changed a hex (it names the color), then `./generate.py`. Every theme in `themes/` is rebuilt from [`templates/`](templates), so they all stay the same. Bitwig's file is the exception: its shades are tuned by hand. GitHub's and YouTube's colors come from their own dark themes: `./web-colors.py` maps them again when they change.

## License

[CC BY-NC-SA 4.0](LICENSE).
