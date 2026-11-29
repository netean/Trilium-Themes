# Trilium / TriliumNext Custom Themes Pack

Nine themes in three groups: light, dark and "radical". All of them are built on Trilium's **classic** theme and use its variable names.

## Labels

Trilium lists a CSS code note as a theme when it has **one** label:

- `#appTheme=<theme name>`, for example `#appTheme=abyssal-biolume`

Leave out `#appThemeBase`. Trilium only accepts `next`, `next-light` or `next-dark` there, and those would put these themes on top of the newer theme, whose variables they don't set. Each theme says whether it is light or dark itself, with `--theme-style`.

When adding the label in the note's Owned Attributes, type `#appTheme=abyssal-biolume` into the attribute bar, or add a label named `appTheme` (no `#`) with the value `abyssal-biolume`.

## Themes

| File | Theme | `#appTheme=` | Style |
|---|---|---|---|
| `01-light-vellum-and-ink.css` | Vellum & Ink (Light) | `vellum-and-ink` | light |
| `02-light-celadon-mist.css` | Celadon Mist (Light) | `celadon-mist` | light |
| `03-light-porcelain-and-cobalt.css` | Porcelain & Cobalt (Light) | `porcelain-and-cobalt` | light |
| `04-dark-obsidian-and-amber.css` | Obsidian & Amber (Dark) | `obsidian-and-amber` | dark |
| `05-dark-abyssal-biolume.css` | Abyssal Biolume (Dark) | `abyssal-biolume` | dark |
| `06-dark-velvet-and-aubergine.css` | Velvet & Aubergine (Dark) | `velvet-and-aubergine` | dark |
| `07-radical-amber-crt-phosphor.css` | Amber CRT Phosphor (1983) (Radical) | `amber-crt-phosphor` | dark |
| `08-radical-neo-brutalist-zine.css` | Neo-Brutalist Zine (Radical) | `neo-brutalist-zine` | light |
| `09-radical-blueprint-cyanotype.css` | Blueprint Cyanotype (Radical) | `blueprint-cyanotype` | dark |

## Fonts

- **Vellum & Ink** and **Velvet & Aubergine** set note text in **Newsreader**, an editorial serif. It is embedded in those two theme files (SIL Open Font License 1.1), so it works on every client, offline too, without installing anything.
- Code and the monospace themes use JetBrains Mono when it's installed, otherwise the copy that ships with Trilium.
- If a theme's fonts don't change, turn off **Override theme fonts** in Options → Appearance.

## Installing

The quickest way is the install script in the parent folder, which adds every theme in this folder to your Trilium server:

```bash
python3 ../install_themes.py . --server https://your-trilium-server --token YOUR_ETAPI_TOKEN
```

To add one by hand:

1. Create a **Code** note with the language set to **CSS** and paste the theme into it.
2. Add the `#appTheme` label from the table above.
3. Go to **Options → Appearance → Theme**, pick the theme and reload (Ctrl+R / Cmd+R).
