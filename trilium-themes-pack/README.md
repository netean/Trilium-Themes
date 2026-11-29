# Trilium / TriliumNext Custom Themes Pack (Fixed)

## Exact Label Requirements in Trilium
Trilium only registers a CSS Code Note as a selectable theme when **both** of these Owned Attributes (Labels) are present and exact:
- **Name:** `appTheme` | **Value:** exact slug (e.g. `abyssal-biolume`)
- **Name:** `appThemeBase` | **Value:** `dark` or `light`

*(Note: When adding labels in the Owned Attributes UI, type `appTheme` without a leading `#`, or paste `#appTheme=abyssal-biolume` into the quick-attribute input bar so Trilium parses the name/value pair properly.)*

## Theme Slugs & Base Styles
1. `01-light-vellum-and-ink.css` -> `appTheme` = `vellum-and-ink`, `appThemeBase` = `light`
2. `02-light-celadon-mist.css` -> `appTheme` = `celadon-mist`, `appThemeBase` = `light`
3. `03-light-porcelain-and-cobalt.css` -> `appTheme` = `porcelain-and-cobalt`, `appThemeBase` = `light`
4. `04-dark-obsidian-and-amber.css` -> `appTheme` = `obsidian-and-amber`, `appThemeBase` = `dark`
5. `05-dark-abyssal-biolume.css` -> `appTheme` = `abyssal-biolume`, `appThemeBase` = `dark`
6. `06-dark-velvet-and-aubergine.css` -> `appTheme` = `velvet-and-aubergine`, `appThemeBase` = `dark`
7. `07-radical-amber-crt-phosphor.css` -> `appTheme` = `amber-crt-phosphor`, `appThemeBase` = `dark`
8. `08-radical-neo-brutalist-zine.css` -> `appTheme` = `neo-brutalist-zine`, `appThemeBase` = `light`
9. `09-radical-blueprint-cyanotype.css` -> `appTheme` = `blueprint-cyanotype`, `appThemeBase` = `dark`
