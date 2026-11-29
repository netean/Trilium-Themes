# Trilium-Themes
Custom themes for [Trilium Notes](https://github.com/TriliumNext/Trilium).

| File | `#appTheme=` | `#appThemeBase=` | What it is |
|---|---|---|---|
| `cupertino-light.css` | `cupertino-light` | `next-light` | Light theme modelled on the Obsidian [Cupertino](https://github.com/svnaxis/obsidian-cupertino) theme (macOS look) |
| `cupertino-dark.css` | `cupertino-dark` | `next-dark` | Dark version of the same |
| `cupertino-sandstone.css` | `cupertino-sandstone` | `next-light` | Cupertino with warm off-white paper tones, a terracotta accent and plum tags |
| `cupertino-verdigris.css` | `cupertino-verdigris` | `next-dark` | Cupertino in deep blue-green, like weathered copper, with brass accents |
| `default-light.css` | `default-light` | `next-light` | Every colour variable from Trilium's built-in light theme, ready to edit |
| `default-dark.css` | `default-dark` | `next-dark` | Every colour variable from Trilium's built-in dark theme, ready to edit |

## Installing

1. In Trilium, create a new note and set its type to **Code → CSS**.
2. Paste in one of the files.
3. Add the two labels from the table, for example `#appTheme=cupertino-dark` and `#appThemeBase=next-dark`.
4. Go to **Options → Appearance → Theme**, pick the theme and reload (Ctrl+R).

`#appThemeBase` loads Trilium's own Next theme underneath, so these files only change what differs.
If the font doesn't change, turn off **Override theme fonts** in Options → Appearance.
SF Pro only shows on macOS and iOS. Other systems fall back to their own system font.

## Previews

`screenshots/` holds previews of each theme. They come from a mock-up page that uses the theme's own colours,
not from a running copy of Trilium, so treat them as a guide to the palette rather than exact screenshots.

| Cupertino Light | Cupertino Dark |
|---|---|
| ![](screenshots/cupertino-light.png) | ![](screenshots/cupertino-dark.png) |
| **Cupertino Sandstone** | **Cupertino Verdigris** |
| ![](screenshots/cupertino-sandstone.png) | ![](screenshots/cupertino-verdigris.png) |
| **Default Light** | **Default Dark** |
| ![](screenshots/default-light.png) | ![](screenshots/default-dark.png) |

### Left-hand menu

All four themes include a "Keep navigation icons visible" block at the end of the file. It makes sure the launcher bar and note-tree icons always show, and leaves icon fonts alone so custom icon packs keep working.

![](screenshots/left-menu-comparison.png)
