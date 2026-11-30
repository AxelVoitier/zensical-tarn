# Adjust a colour

Override a CSS custom property in your own stylesheet to change a colour on an
existing Tarn site. This example changes the text colour of inline code in light
mode through `--tarn-inline-ink`, the named value that controls that colour.

## Add the colour override

Create `docs/stylesheets/extra.css`, or add this rule to that file if it exists:

```css title="docs/stylesheets/extra.css"
[data-md-color-scheme="default"] {
  --tarn-inline-ink: #5b2a7a;
}
```

The `default` selector limits the override to light mode. To choose a separate
dark-mode colour, add another rule with `data-md-color-scheme="slate"`, using a
colour suited to its background.

## Load the stylesheet

Add the stylesheet path to `extra_css` in your existing `[project]` table:

```toml title="zensical.toml"
[project]
extra_css = ["stylesheets/extra.css"]
```

If `extra_css` already exists, keep its entries and append
`"stylesheets/extra.css"` so your override loads last. Edit the existing
`[project]` table rather than creating a second one.

## Preview the change

Add an inline code example to a Markdown page:

```markdown
Run `example` to continue.
```

Run `zensical serve` and open that page in light mode. The word `example` should
use `#5b2a7a` on the existing inline-code background, as will other inline code
outside links. Code blocks retain their existing colours. Switch to dark mode
to confirm that the inline code still uses Tarn's dark-mode colour.

## Check the contrast

Use [WebAIM's Contrast Checker](https://webaim.org/resources/contrastchecker/?fcolor=5B2A7A&bcolor=D9D3CC)
to compare the text colour with its background. The link fills in this example's
colours for you:

| Checker field | Value | Source |
| --- | --- | --- |
| Foreground | `#5b2a7a` | Your `--tarn-inline-ink` override |
| Background | `#d9d3cc` | Tarn's default light-mode `--tarn-inline-bg` |

Read the Contrast Ratio and the WCAG AA result under Normal Text. The ratio
must be at least 4.5:1, and this pair passes at about 6.87:1. When choosing another
colour, replace the foreground value in the checker. If you also change the
background or dark mode, check each actual colour pair separately.

Choose other variables from [CSS custom properties](../reference/css-properties.md).
See [Choose the default colour mode](set-default-colour-mode.md) to change the
initial scheme, or [Why these colours](../explanation/colour.md) for the palette's
roles and contrast checks.

## Example result

The inline word `example` now uses `#5b2a7a` in light mode:

![The text Run example to continue, with example shown as purple inline code on Tarn's light background](../assets/screenshots/adjust-colour-result.png)
