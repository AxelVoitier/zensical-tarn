# Set or remove a page's badge

Set a page's badge to match its purpose when that differs from its section, or
hide the badge on a section overview. A page override controls the badge above
the title independently of the section's navigation decoration.

Badges must be enabled site-wide before a page can display one. Under
`project.extra.tarn`, both `enabled` and `badges` default to `true`. If either is
`false`, enable it in [Tarn settings](../reference/configuration.md#tarn-settings)
before using a page override to display a badge.

Add the following to the page's YAML front matter. If the page already has front
matter, add `tarn` to that block:

```yaml
---
tarn:
  type: howto
---
```

Choose `tutorial`, `howto`, `reference`, or `explanation` for the badge you want.
Here, `howto` selects the How-to guide badge, including for a page outside a
how-to section.

To hide the badge on this page instead, set `tarn.type` to `none`:

```yaml
---
tarn:
  type: none
---
```

To return to the automatic badge for the page's section, remove `tarn.type`.
The [section mapping](../reference/section-folders.md) determines which badge
appears by default, if any.

Build or preview the site and open the page. With badges enabled, the selected
badge appears above the title. With `none`, the badge is absent. The navigation
decoration stays the same in both cases.

For badge label translations and site-wide controls, see
[Tarn settings](../reference/configuration.md#tarn-settings). For the relationship
between page badges and section decoration, read
[Diátaxis navigation](../explanation/diataxis-navigation.md).
