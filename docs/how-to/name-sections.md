# Name your sections

Map your existing documentation folders to Tarn's Diátaxis classifications while
keeping their names and page URLs. For example, classifying a `tasks` folder as
how-to gives it a blue navigation dot and its pages an automatic “How-to guide”
badge.

With Tarn selected and navigation defined in `zensical.toml`, add mappings for
the folders whose classification you want to change. Tarn already recognises
the usual [section folders](../reference/section-folders.md), so those can keep
their defaults.

The examples use this site layout, with its pages already included in the
navigation:

```text
my-docs/
├── zensical.toml
└── docs/
    ├── index.md
    ├── getting-started/index.md
    ├── tasks/deploy.md
    ├── architecture/index.md
    ├── examples/index.md
    └── release-notes/index.md
```

The `tasks/deploy.md` file becomes `tasks/deploy/` with Zensical's default
directory URLs. Substitute your own folder names in the mappings below.

<a id="steps"></a>

## Map your URL folders

Add a `project.extra.tarn.sections` table to `zensical.toml`. If the table
already exists, edit it rather than adding a second one:

```toml
[project.extra.tarn.sections]
getting-started = "tutorial"
tasks = "howto"
architecture = "explanation"
examples = "primary"
release-notes = "secondary"
```

Each key matches the first segment of a site-relative URL, without slashes or a
trailing `.html`. Both `tasks/deploy/` and `tasks.html` therefore use `tasks`,
even when the navigation title is “Deployment”. If your site is published under
`/project/`, leave that deployment prefix out of the key.

Choose each value for the navigation and badge that you want:

| Value | Navigation | Automatic page badge |
| --- | --- | --- |
| `tutorial` | Green dot | Tutorial |
| `howto` | Blue dot | How-to guide |
| `reference` | Slate dot | Reference |
| `explanation` | Ochre dot | Explanation |
| `primary` | Plain text without a dot | None |
| `secondary` | Quieter text without a dot | None |

Each mapping overrides one default, leaving other aliases active. For example,
`guides` still means `howto` unless you override it, and unrecognised folders
remain secondary. The `primary` classification gives a section such as
`examples` ordinary navigation without an automatic badge.

## Put secondary sections at the end

In your existing `project.nav` list, place secondary entries together after
the main sections. With the example mappings, put “Release notes” after the
Diátaxis sections and “Examples”.

Tarn preserves your navigation order when you change a classification. To place
secondary entries on the right of the tab bar, or below a separator in the
sidebar, group them at the end of `nav`.

<a id="final-result"></a>

## Check the mapped pages

Run `zensical serve` from your site directory, then open a page inside each
mapped folder. With navigation decoration and badges enabled, `tasks/deploy/`
has a blue navigation dot and a “How-to guide” badge above its title.
An `examples` page has plain navigation and no automatic badge. A
`release-notes` page has quieter navigation and no automatic badge.

If a result differs, check the first URL segment against the table key. For
nested navigation, Tarn classifies a section using its index or first linked
page, so check that page's URL. Then check the switches under
`project.extra.tarn`: `enabled` controls both navigation decoration and badges,
while `navigation` and `badges` control them separately. All three default to
`true`.

<a id="next-steps"></a>

If an individual page needs a different badge, [set or remove its badge](set-page-type.md).
A page badge override does not change the section's navigation classification.
For all supported settings, see [Configuration](../reference/configuration.md).

## Example result

With these mappings and Release notes last in `nav`, the tab header looks like
this. Getting started, Tasks and Architecture have coloured dots. Examples has
no dot, and Release notes uses quieter text on the right.

![Tab header with mapped Getting started, Tasks and Architecture sections, a plain Examples tab and secondary Release notes](../assets/screenshots/mapped-sections-tabs.png)
