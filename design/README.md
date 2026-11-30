# Design sources

The theme's design tokens and supplied logo artwork live here. Edit the tokens
to change the generated stylesheet, and use the logo files for Tarn's own mark.

| Path | Contents |
| --- | --- |
| `tokens.json` | Design tokens for both colour schemes, with usage notes, type scale, spacing, radii and shadow. This is the source of truth for the theme's colours. `scripts/build_css.py` generates `src/zensical_tarn/assets/stylesheets/tarn.css` from it. |
| `logo/` | Tarn's own logo (below) and its PNG exports. |

These files were exported from the original AI-assisted design system. The
original Tarn design assets are copyright Axel Voitier and use the Apache 2.0
licence in the repository root. The licence grants no trademark rights.

## Logo

Tarn's mark shows a mountain ridge above still water, drawn within a rounded blue
tile. Its construction uses:

- A 24 × 24 tile with corner radius 5 and fill `#2563c8`, the same in both themes.
- A white glyph within the central 16 × 16 area, using lines with 2-unit round strokes.

The flow logo in the minimal example uses the same tile and stroke style with
a different glyph. These details describe the supplied artwork, and a site's
own logo can use its own shape, colours and lettering. See
[Add a project logo](../docs/how-to/add-project-logo.md) to configure one.

| File | Use |
| --- | --- |
| `tarn-logo.svg` | Header logo (`theme.logo`) |
| `tarn-favicon.svg` | Favicon (`theme.favicon`), using the same drawing |
| `tarn-logo-mono.svg` / `tarn-logo-mono-light.svg` | One-colour glyph for light / dark backgrounds |
| `tarn-logo-512.png`, `tarn-apple-touch-icon.png`, `tarn-favicon-32.png` | Raster exports |
| `tarn-lockup.png` | Logo with name, in light and dark versions |
