# Trilium-Themes
Custom themes for [Trilium Notes](https://github.com/TriliumNext/Trilium). All theme files are in `trilium-themes-pack/`, which has its own README for the nine pack themes. Every theme uses sans-serif fonts.

## Note
> [!NOTE]  
> These are a mixture of Claude created/ported themese (the ones from Obsidian) and a random selection of themes I asked Gemini 4 to create.
(Gemini couldn't get the CSS to work AT ALL so I had to get Claude to fix all the errors)


> [!TIP]
> Original Gemini Prompt
> can you mock up some new and different, but stylish themes for Trilium notes client.
give me multiple examples of light and dark themes and give me a few radical themes 


| File | `#appTheme=` | `#appThemeBase=` | What it is |
|---|---|---|---|
| `trilium-themes-pack/cupertino-light.css` | `cupertino-light` | `next-light` | Light theme modelled on the Obsidian [Cupertino](https://github.com/svnaxis/obsidian-cupertino) theme by Alexis C ([svnaxis](https://github.com/svnaxis)) (macOS look) |
| `trilium-themes-pack/cupertino-dark.css` | `cupertino-dark` | `next-dark` | Dark version of the same |
| `trilium-themes-pack/cupertino-sandstone.css` | `cupertino-sandstone` | `next-light` | Cupertino with warm off-white paper tones, a terracotta accent and plum tags |
| `trilium-themes-pack/cupertino-verdigris.css` | `cupertino-verdigris` | `next-dark` | Cupertino in deep blue-green, like weathered copper, with brass accents |
| `trilium-themes-pack/default-light.css` | `default-light` | `next-light` | Every colour variable from Trilium's built-in light theme, ready to edit |
| `trilium-themes-pack/default-dark.css` | `default-dark` | `next-dark` | Every colour variable from Trilium's built-in dark theme, ready to edit |

## Installing on a Trilium server (all themes at once)

`install_themes.py` adds every theme in this repository to a Trilium server's database, so any client that uses that server can choose them. It needs Python 3 and nothing else.

1. In Trilium, go to **Options → ETAPI** and create a token.
2. Run:

   ```bash
   python3 install_themes.py --server https://your-trilium-server --token YOUR_ETAPI_TOKEN
   ```

   You can set `TRILIUM_ETAPI_TOKEN` instead of passing `--token`.
3. In each client, open **Options → Appearance → Theme**, pick a theme and reload.

The themes are stored as CSS notes under a **Trilium Themes** note at the top of the tree. Each note is titled with the theme's readable name (from a "Theme:" line or the first line of the file's header comment) and its theme name, e.g. "Cupertino Sandstone (cupertino-sandstone)". Running the script again updates the existing theme notes instead of creating duplicates, so re-run it whenever you pull new versions.

### Installing a folder of themes

Point the script at any folder (or several folders and files) to install every `.css` theme in it, including themes you've downloaded from elsewhere:

```bash
python3 install_themes.py ~/Downloads/my-themes --server https://your-trilium-server --token YOUR_ETAPI_TOKEN
python3 install_themes.py ~/themes/a ~/themes/b/night.css --server ... --token ...
```

- Themes from this repository keep the names and labels written at the top of each file.
- Other `.css` files are installed under their file name, so `Ocean Breeze.css` becomes the theme `ocean-breeze`.
- Those themes use Trilium's older (legacy) base unless you add `--base next`, `--base next-light` or `--base next-dark`. Most older community themes expect the legacy base. Re-running without `--base` leaves an installed theme's base as it was.
- If two files would end up with the same theme name, the script stops and tells you which ones to rename.

Options:

- `-r` / `--recursive` also looks in subfolders.
- `--base` sets the base for themes whose file doesn't specify one.
- `--only cupertino-dark cupertino-light` installs just those themes.
- `--dry-run` shows what would change without changing anything.
- `--help` lists everything.

## Installing one theme by hand

1. In Trilium, create a new note and set its type to **Code → CSS**.
2. Paste in one of the files.
3. Add the two labels from the table, for example `#appTheme=cupertino-dark` and `#appThemeBase=next-dark`.
4. Go to **Options → Appearance → Theme**, pick the theme and reload (Ctrl+R).

`#appThemeBase` loads Trilium's own Next theme underneath, so these files only change what differs.
If the font doesn't change, turn off **Override theme fonts** in Options → Appearance.
SF Pro only shows on macOS and iOS. Other systems fall back to their own system font.

## Previews

Every theme in `trilium-themes-pack/`. These come from a mock-up page drawn with each theme's own colours and fonts on the matching Trilium base, not from a running copy of Trilium, so treat them as a guide to the look rather than exact screenshots.

![All themes](screenshots/all-themes.png)

### Cupertino and Default

| | |
|---|---|
| **Cupertino Light** (`cupertino-light`) | **Cupertino Dark** (`cupertino-dark`) |
| ![Cupertino Light](screenshots/cupertino-light.png) | ![Cupertino Dark](screenshots/cupertino-dark.png) |
| **Cupertino Sandstone** (`cupertino-sandstone`) | **Cupertino Verdigris** (`cupertino-verdigris`) |
| ![Cupertino Sandstone](screenshots/cupertino-sandstone.png) | ![Cupertino Verdigris](screenshots/cupertino-verdigris.png) |
| **Default Light** (`default-light`) | **Default Dark** (`default-dark`) |
| ![Default Light](screenshots/default-light.png) | ![Default Dark](screenshots/default-dark.png) |

### Theme pack

| | |
|---|---|
| **Vellum & Ink (Light)** (`vellum-and-ink`) | **Celadon Mist (Light)** (`celadon-mist`) |
| ![Vellum & Ink (Light)](screenshots/vellum-and-ink.png) | ![Celadon Mist (Light)](screenshots/celadon-mist.png) |
| **Porcelain & Cobalt (Light)** (`porcelain-and-cobalt`) | **Obsidian & Amber (Dark)** (`obsidian-and-amber`) |
| ![Porcelain & Cobalt (Light)](screenshots/porcelain-and-cobalt.png) | ![Obsidian & Amber (Dark)](screenshots/obsidian-and-amber.png) |
| **Abyssal Biolume (Dark)** (`abyssal-biolume`) | **Velvet & Aubergine (Dark)** (`velvet-and-aubergine`) |
| ![Abyssal Biolume (Dark)](screenshots/abyssal-biolume.png) | ![Velvet & Aubergine (Dark)](screenshots/velvet-and-aubergine.png) |
| **Amber CRT Phosphor (1983) (Radical)** (`amber-crt-phosphor`) | **Neo-Brutalist Zine (Radical)** (`neo-brutalist-zine`) |
| ![Amber CRT Phosphor (1983) (Radical)](screenshots/amber-crt-phosphor.png) | ![Neo-Brutalist Zine (Radical)](screenshots/neo-brutalist-zine.png) |
| **Blueprint Cyanotype (Radical)** (`blueprint-cyanotype`) |  |
| ![Blueprint Cyanotype (Radical)](screenshots/blueprint-cyanotype.png) |  |

## Credits

### Cupertino for Obsidian

The four Cupertino themes here (Light, Dark, Sandstone and Verdigris) are modelled on **[Cupertino](https://github.com/svnaxis/obsidian-cupertino)**, the Obsidian theme created by **Alexis C** ([svnaxis](https://github.com/svnaxis)). It was named Best Theme in Obsidian's Gems of the Year 2024.

- Original theme: [github.com/svnaxis/obsidian-cupertino](https://github.com/svnaxis/obsidian-cupertino)
- In Obsidian: [community.obsidian.md/themes/cupertino](https://community.obsidian.md/themes/cupertino)
- Support the author: [buymeacoffee.com/svnaxis](https://www.buymeacoffee.com/svnaxis)

These are Trilium ports written from scratch, not copies of the original CSS. The colours, shapes, type and sidebar behaviour follow Cupertino's macOS look. Cupertino is released under the MIT licence, Copyright (c) 2026 svnaxis. All credit for the original design goes to its author. Please report problems with these Trilium versions here, not to the Cupertino project.

### Trilium

The Default Light and Default Dark themes are editable copies of the colour settings from Trilium's built-in themes, by the [TriliumNext](https://github.com/TriliumNext/Trilium) project (AGPL-3.0).
