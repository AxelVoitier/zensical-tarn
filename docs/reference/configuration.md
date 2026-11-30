# Configuration

Tarn's configuration controls page badges, navigation decoration, fonts and colours.
The project defines the navigation layout, and Tarn styles that layout. Select
the theme in `zensical.toml`:

```toml
[project.theme]
name = "tarn"
```

Tarn requires Python 3.11 or newer and pins Zensical to version 0.0.74.
Its navigation template overrides are checked against that release.

## Tarn settings

Tarn's own settings live under `project.extra.tarn`. All settings are optional
and retain their defaults when omitted. The `sections` and `labels` tables merge
entry by entry, so a project override replaces only the matching default.

| Setting | Type | Default | Effect |
| --- | --- | --- | --- |
| `enabled` | boolean | `true` | Enables Diátaxis badges and navigation decoration. `false` disables both. |
| `badges` | boolean | `true` | Enables page badges when `enabled` is also `true`. |
| `navigation` | boolean | `true` | Enables section dots and secondary-section styling when `enabled` is also `true`. |
| `sections` | table of strings | [Section folders](section-folders.md) | Overrides individual section classifications. Unspecified defaults remain in effect. |
| `labels` | table of strings | English labels below | Overrides individual badge labels. Plain text is escaped as HTML. |
| `credit` | boolean | `true` | Shows the linked Tarn theme credit beside Zensical's footer attribution. Independent of the Diátaxis switches. |
| `credit_url` | string | `https://axelvoitier.github.io/zensical-tarn/` | Destination of the Tarn footer link. |

This example hides page badges, changes three section classifications and defines
two translated badge labels:

```toml
[project.extra.tarn]
badges = false

[project.extra.tarn.sections]
getting-started = "tutorial"
release-notes = "secondary"
examples = "primary"

[project.extra.tarn.labels]
tutorial = "Tutoriel"
howto = "Procédure"
```

For `mkdocs.yml` configuration read by Zensical, use the equivalent structure
under `extra.tarn`. MkDocs itself has not been verified.

### Decoration and credit switches

The decoration switches control whether Tarn displays badges and navigation
decoration, while its stylesheet and other theme styling remain in place.
`enabled = false` hides both. To hide only one, set `badges = false` or
`navigation = false`. A disabled switch takes precedence over page metadata
and section mappings.

Footer credits have separate controls. The default footer reads “Made with
Zensical and the Tarn theme”. Set `project.extra.generator = false` to hide both
credits, or `credit = false` under `project.extra.tarn` to hide only Tarn's credit.
Both retain project copyright text. The `credit_url` setting changes Tarn's
link destination, with an empty value falling back to the default URL.

### Section classifications

Each key in `sections` is the first segment of a site-relative URL, without
slashes. A direct page such as `reference.html` uses `reference` as its key.
Values are `tutorial`, `howto`, `reference`, `explanation`, `primary`, or
`secondary`. `primary` gives ordinary navigation without a dot. `secondary`
gives quieter navigation separated from primary sections. Neither gives an
automatic badge.

Classification follows the URL rather than the entry's position or title in
navigation. The homepage therefore defaults to `primary` wherever it appears.
For nested navigation, Tarn uses the first linked page or the section index when
Zensical selects one. External links are always secondary, regardless of their
target folder, and an explicit page badge affects only that page's badge.

The default aliases are listed in [Section folders](section-folders.md).
An unknown URL segment defaults to `secondary`. An invalid value in an explicit
`sections` mapping falls back to `primary`, even when the key matches a built-in
alias.

Keep secondary entries together at the end of `nav` to place them at the right
of the tab bar, or below a separator in the sidebar. Tarn preserves the order
of the project's navigation. See [Name your sections](../how-to/name-sections.md)
for a mapping task.

### Badge labels

| Key | Default label |
| --- | --- |
| `tutorial` | Tutorial |
| `howto` | How-to guide |
| `reference` | Reference |
| `explanation` | Explanation |

Label overrides affect badges. Navigation titles remain those in the project's
`nav` configuration.

## Page front matter

Page metadata in the opening YAML block can override the badge classification:

```yaml
---
tarn:
  type: howto
---
```

By default, the badge follows the page's URL classification, including section
overrides. Setting `tarn.type` replaces that classification for the page's badge.
The badge types are `tutorial`, `howto`, `reference`, and `explanation`. Use `none`
to suppress the badge. Any other value also produces no badge.

The site-wide switches still apply: `enabled = false` or `badges = false`
suppresses badges even when the page specifies a valid type. See
[Set or remove a page's badge](../how-to/set-page-type.md) for examples.

## Zensical defaults supplied by Tarn

Tarn supplies the following Zensical defaults through
[`mkdocs_theme.yml`](https://github.com/AxelVoitier/zensical-tarn/blob/main/src/zensical_tarn/mkdocs_theme.yml).
A project setting replaces the corresponding theme default.

| Option | Default |
| --- | --- |
| `font.text` | `Atkinson Hyperlegible Next` |
| `font.code` | `Atkinson Hyperlegible Mono` |
| `features` | `navigation.tabs`, `navigation.indexes` |
| `palette` | Light (`default`) and dark (`slate`), following the system setting, both with `primary = "custom"` and `accent = "custom"` |
| `icon.admonition` | Lucide icons listed below |

The `icon.admonition` defaults are:

| Admonition | Icon |
| --- | --- |
| `note` | `lucide/info` |
| `abstract` | `lucide/list` |
| `info` | `lucide/info` |
| `tip` | `lucide/lightbulb` |
| `success` | `lucide/check` |
| `question` | `lucide/circle-help` |
| `warning` | `lucide/triangle-alert` |
| `failure` | `lucide/x` |
| `danger` | `lucide/zap` |
| `bug` | `lucide/bug` |
| `example` | `lucide/flask-conical` |
| `quote` | `lucide/quote` |

!!! note "List replacement"

    Project `features` and `palette` values replace the complete default lists.
    Include every entry that the project needs. Tarn does not append defaults
    or add features back after replacement.

See [sidebar navigation](../how-to/use-sidebar-navigation.md) for a complete
feature-list example.

### Palettes

Tarn supplies the light `default` scheme and the dark `slate` scheme. A project
can use either scheme alone or both with a mode toggle. An empty palette list
uses a light fallback. Arbitrary custom scheme names do not select additional
Tarn palettes.

Within either scheme, `primary = "custom"` and `accent = "custom"` select Tarn's
blue link and control colours. Explicitly selecting named Zensical primary or
accent colours retains those colours. For CSS overrides, see
[Adjust a colour](../how-to/adjust-colours.md).

The default palette list follows the system preference unless a reader has
saved a choice. Its light palette offers `lucide/moon` with the label “Switch to
dark mode”, and its dark palette offers `lucide/sun` with the label “Switch to
light mode”. To start new visitors in a particular mode while retaining the
toggle, see [Choose the default colour mode](../how-to/set-default-colour-mode.md).

### Fonts and CSS

Zensical's font loader loads the configured fonts. Setting `font = false`
disables the loader, so the site uses Zensical's system fallback unless the
project supplies its own fonts. Tarn does not force an unloaded Atkinson font. See
[Self-host the fonts](../how-to/self-host-fonts.md) for a project-supplied font setup.

Tarn's stylesheet loads before Zensical's configured font declarations and the
project's `extra_css`. Project CSS can override Tarn's variables. Branding assets
use Zensical's `logo` and `favicon` theme settings, as shown in
[Add a project logo](../how-to/add-project-logo.md).

### Local templates

A local `overrides/main.html` can preserve Tarn's styles and badges by extending
its named base template:

```jinja
{% extends "tarn.html" %}
{% block extrahead %}
  {{ super() }}
  <meta name="example" content="local override">
{% endblock %}
```

Set `custom_dir = "overrides"` in `project.theme`. Extending Zensical's
`base.html` directly bypasses Tarn's template blocks.

## Generated site files

The consuming project's exclusion configuration controls which theme package
files reach the generated site. Without exclusions, Zensical 0.0.74 copies files
including `__init__.py`, `__pycache__/__init__.cpython-<version>.pyc`, and
`mkdocs_theme.yml`. This is a verified limitation of the pinned release, and
Tarn does not remove the files automatically.

The following project-level configuration excludes these paths from the output:

```toml
[project.plugins.exclude]
glob = ["__init__.py", "__pycache__/*", "mkdocs_theme.yml"]
```

This configuration belongs at `project.plugins.exclude`, outside `project.theme`
and `project.extra.tarn`, because theme defaults merge into `project.theme` and
cannot set project-level plugin configuration. If the project already defines
the exclusion table, add the patterns to its existing `glob` list. The patterns
also exclude documentation assets with matching paths.

The package check builds sites with an installed wheel. It reproduces the known
files in the minimal example without exclusions, then requires clean output with
these exclusions. Tarn's own documentation also uses the exclusions. See the
[generated-site checks](https://github.com/AxelVoitier/zensical-tarn/blob/main/scripts/README.md#generated-site-contents)
for the verification details.
