# Trilium / TriliumNext Custom Themes Pack

This archive contains 9 custom CSS themes across Light, Dark, and Radical styles:

### Light Themes
1. `01-light-vellum-and-ink.css` (`#appTheme=vellum-and-ink`, `#appThemeBase=light`)
2. `02-light-celadon-mist.css` (`#appTheme=celadon-mist`, `#appThemeBase=light`)
3. `03-light-porcelain-and-cobalt.css` (`#appTheme=porcelain-and-cobalt`, `#appThemeBase=light`)

### Dark Themes
4. `04-dark-obsidian-and-amber.css` (`#appTheme=obsidian-and-amber`, `#appThemeBase=dark`)
5. `05-dark-abyssal-biolume.css` (`#appTheme=abyssal-biolume`, `#appThemeBase=dark`)
6. `06-dark-velvet-and-aubergine.css` (`#appTheme=velvet-and-aubergine`, `#appThemeBase=dark`)

### Radical Themes
7. `07-radical-amber-crt-phosphor.css` (`#appTheme=amber-crt-phosphor`, `#appThemeBase=dark`)
8. `08-radical-neo-brutalist-zine.css` (`#appTheme=neo-brutalist-zine`, `#appThemeBase=light`)
9. `09-radical-blueprint-cyanotype.css` (`#appTheme=blueprint-cyanotype`, `#appThemeBase=dark`)

## Installation in Trilium / TriliumNext
1. Create a new **Code Note** with syntax type **CSS** (or import a `.css` file directly into your note tree).
2. Paste the contents of the theme file into the note.
3. Open **Owned Attributes** on that note and add:
   - Label `#appTheme` set to the theme slug (e.g., `obsidian-and-amber`)
   - Label `#appThemeBase` set to `light` or `dark` (as noted in each file's header comment)
4. Open **Options → Appearance → Theme**, select your new theme from the dropdown, and reload the client (`Ctrl+R` / `Cmd+R`).
