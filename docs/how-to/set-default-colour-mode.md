# Choose the default colour mode

Choose light or dark mode as the starting point for new visitors to your site,
while keeping the toggle that lets them choose either mode. This overrides Tarn's
default of following the visitor's system preference.

## Set the palette order

Add one of the following configurations to `zensical.toml`, after your existing
`[project.theme]` settings. If you already define `project.theme.palette`,
replace that definition with the selected configuration.

The first entry sets the initial mode: `default` is light and `slate` is dark.
Leaving `media` out of both entries makes their order determine the initial mode
regardless of system preference. The `custom` primary and accent settings retain
Tarn's colours.

=== "Light first"

    ```toml
    [[project.theme.palette]]
    scheme = "default"
    primary = "custom"
    accent = "custom"
    toggle = { icon = "lucide/moon", name = "Switch to dark mode" }

    [[project.theme.palette]]
    scheme = "slate"
    primary = "custom"
    accent = "custom"
    toggle = { icon = "lucide/sun", name = "Switch to light mode" }
    ```

=== "Dark first"

    ```toml
    [[project.theme.palette]]
    scheme = "slate"
    primary = "custom"
    accent = "custom"
    toggle = { icon = "lucide/sun", name = "Switch to light mode" }

    [[project.theme.palette]]
    scheme = "default"
    primary = "custom"
    accent = "custom"
    toggle = { icon = "lucide/moon", name = "Switch to dark mode" }
    ```

!!! note "Saved choices take precedence"

    The browser remembers a reader's choice of dark or light mode and uses it on
    later visits, including after you change this configuration. Check the new
    initial mode in a browser session with no saved choice.

## Check the initial mode

Run `zensical serve` and open the site in a fresh private browsing session.
Use the opposite system preference to confirm that the site starts in your
chosen mode independently of that preference.

## Check the reader's choice

Use the moon toggle to switch from light to dark, or the sun toggle to switch
from dark to light. Reload the page to confirm that the selected mode is kept.

## Restore the automatic default

To restore Tarn's automatic default, remove the palette override from your
project configuration.

See [palette configuration](../reference/configuration.md#palettes) for the
supported schemes and how project palette lists replace the theme defaults.
For the reasons behind Tarn's colour choices, see
[Why these colours](../explanation/colour.md).
