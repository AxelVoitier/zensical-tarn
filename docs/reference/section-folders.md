# Section folders

Tarn uses the first segment of a page URL to choose its automatic badge and
navigation decoration. The same default aliases apply to page badges, navigation
tabs and the sidebar, regardless of their navigation titles.

## Default aliases

| Classification | First URL segment | Dot | Automatic badge |
| --- | --- | --- | --- |
| `tutorial` | `tutorials`, `tutorial` | green | Tutorial |
| `howto` | `how-to`, `how-tos`, `howto`, `howtos`, `how-to-guides`, `guides` | blue | How-to guide |
| `reference` | `reference`, `references`, `api` | slate | Reference |
| `explanation` | `explanation`, `explanations`, `concepts` | ochre | Explanation |
| `primary` | Empty segment (`""`), `index` | none | none |
| `secondary` | `about`, `contributing`, `changelog`, and any other segment | none | none |

`primary` gives ordinary navigation without a dot. `secondary` gives quieter
navigation separated from primary sections. Classification preserves the
navigation order defined by the project.

## Page URL matching

Matching uses the first segment of a site-relative URL and removes a trailing
`.html` from that segment. For example, `reference/types/` and `reference.html`
both match `reference`. A deployment prefix such as `/project/` in `site_url`
is not part of that segment. Both directory URLs and
`use_directory_urls = false` are supported.

The homepage uses the empty segment for directory URLs or `index` for
`index.html`. Its URL determines its classification regardless of its navigation
position. The `index` alias also applies to URLs such as `index/topic/`.
A page at `reference/index.html` matches `reference`, because `index` is not
its first segment.

## Navigation classification

A navigation entry takes its classification from the page it links to. For a
directly linked page, Tarn uses that page's URL. For a section, it uses the
selected index when `navigation.indexes` is enabled, or the first child otherwise.
If that child is another section, Tarn follows the first linked descendant.
Tab navigation repeats index selection within nested sections. The resulting
page URL determines the section's classification, even when its navigation
title or other descendants suggest a different type.

External navigation links always use `secondary`. Tarn does not classify them
by their target URL's folders.

## Overrides and switches

The [`project.extra.tarn.sections`](configuration.md#section-classifications)
table replaces individual aliases while retaining defaults for the others.
Segments without a default or an override use `secondary`. An explicit mapping
with an invalid classification instead falls back to `primary`.
See [Name your sections](../how-to/name-sections.md) for mapping examples.

An explicit [`tarn.type`](configuration.md#page-front-matter) overrides only
that page's badge. A page in a secondary section can therefore display a badge.
See [Set or remove a page's badge](../how-to/set-page-type.md).

The switches under `project.extra.tarn` take precedence over page metadata and
section mappings. Setting `enabled = false` disables both badges and navigation
decoration. To hide only one, set `badges = false` or `navigation = false`.
