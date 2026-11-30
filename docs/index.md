---
tarn:
  type: none
---
# Tarn

Tarn is a documentation theme for [Zensical](https://zensical.org). Calm colours and legible type give readers a quiet surface for reading, while navigation colours and page badges help them distinguish tutorials, how-to guides, reference and explanation.

<div class="tarn-theme-previews">
  <figure>
    <figcaption>Light</figcaption>
    <a href="assets/screenshots/site-howto-light.png">
      <img src="assets/screenshots/site-howto-light.png" alt="A how-to guide rendered with Tarn in light mode">
    </a>
  </figure>
  <figure>
    <figcaption>Dark</figcaption>
    <a href="assets/screenshots/site-howto-dark.png">
      <img src="assets/screenshots/site-howto-dark.png" alt="The same how-to guide rendered with Tarn in dark mode">
    </a>
  </figure>
</div>

[Get started](tutorials/first-site.md){ .md-button .md-button--primary } [Configuration reference](reference/configuration.md){ .md-button }

## What you get

- **Diátaxis navigation cues.** Tarn enables tabs by default and colours recognised documentation sections. Your Zensical configuration determines the sections and their order.
- **Page badges.** Recognised page URLs receive a Tutorial, How-to guide, Reference or Explanation badge by default. You can override individual badges or disable them.
- **Light and dark palettes.** Warm cloud-grey and starlit indigo draw on the same mountain lake by day and night. The packaged defaults follow the reader's system preference unless they save a choice. This documentation site starts in light mode.
- **Legible type.** Atkinson Hyperlegible Next and Atkinson Hyperlegible Mono distinguish characters such as `l`, `1`, `I`, `0` and `O`.
- **Flat styling.** A neutral header, thin dividing lines and five admonition tones keep the visual emphasis on the content.

Use [your own logo](how-to/add-project-logo.md),
[adjust the colours](how-to/adjust-colours.md) or change the fonts through
[Zensical configuration](reference/configuration.md#fonts-and-css).

## Install

Tarn requires Python 3.11 or newer. The development version documented here pins
Zensical to 0.0.74, while the published
[Tarn 1.0.0 release](https://pypi.org/project/zensical-tarn/1.0.0/) pins 0.0.73.
Installing Tarn in an existing Zensical environment may change the installed
Zensical version to match the release's pin.

With an active virtual environment, install
[Tarn from PyPI](https://pypi.org/project/zensical-tarn/):

```bash
python -m pip install zensical-tarn
```

For an existing Zensical site, change `name` in its existing `[project.theme]`
table in `zensical.toml`:

```toml title="zensical.toml"
[project.theme]
name = "tarn"
```

Your explicit font, palette and feature settings still take precedence over
Tarn's defaults. Review the
[theme defaults](reference/configuration.md#zensical-defaults-supplied-by-tarn)
if you want Tarn's default appearance and navigation. For existing template
customisations, see [Local templates](reference/configuration.md#local-templates).

You can keep your existing navigation structure. To use Tarn's styling without
section dots or page badges, set `enabled = false` under `project.extra.tarn`.
See [Decoration and credit switches](reference/configuration.md#decoration-and-credit-switches)
for the independent controls.

For a new site, follow the [first-site tutorial](tutorials/first-site.md) through
installation and navigation configuration.
