# Screenshots

The site and component screenshots come from a Zensical 0.0.74 build of this
repository's `docs/`, using the installed theme and configured Atkinson fonts.
They are captured at a viewport width of 1280 px and 2× scale.

After installing an updated theme, regenerate the screenshots with
`python scripts/capture_screenshots.py`. The script also refreshes the light and
dark home-page previews and the sidebar image embedded in the documentation.
It builds the section-mapping and colour-override examples and captures their
results in `docs/assets/screenshots/`. To refresh only those two guide images,
run `python scripts/capture_screenshots.py --guide-results`.

| Folder | Contents |
| --- | --- |
| `site/` | Full pages, light and dark: home, a tutorial, a how-to, reference, explanation, a secondary section (About), the components page (full length), and the same how-to with sidebar navigation instead of tabs. |
| `components/` | Page elements cropped from the build: header and tabs, sidebar navigation, admonitions, code block, content tabs, table, buttons, Diátaxis badges, inline code / keys / highlight. |
