# Add a project logo

Add your logo to the site header and, optionally, an icon for browser tabs,
called a favicon.

For a Zensical site with Tarn selected, use an SVG or PNG logo that remains
readable at the small size used in the header.

## Set the logo and favicon

1. Copy your logo to `docs/assets/logo.svg`.
   For a PNG, use `docs/assets/logo.png` and change the path below to match.

2. Set the logo path in `zensical.toml`:

    ```toml
    [project.theme]
    name = "tarn"
    logo = "assets/logo.svg"
    ```

    Merge these values into your existing `[project.theme]` section, using a path
    relative to `docs/`.

3. To set a favicon, copy the icon to `docs/assets/favicon.svg`.
   Add this setting to the same `[project.theme]` section:

    ```toml
    favicon = "assets/favicon.svg"
    ```

    You can use `assets/logo.svg` here to reuse the header logo.

## Check the result

Run `zensical serve` and view the site in both colour modes. Check that the logo
appears beside the site name and remains visible against both backgrounds.
If you configured a favicon, check that it appears in the browser tab too.

See [Adjust a colour](adjust-colours.md) to customise the palette. The
[design sources](https://github.com/AxelVoitier/zensical-tarn/blob/main/design/README.md#logo)
describe how Tarn's own logo and the example flow logo were drawn.
