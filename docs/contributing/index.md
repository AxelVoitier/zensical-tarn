---
tarn:
  type: none
---
# Contributing

Set up a local Tarn checkout to preview theme and documentation changes, then
choose the checks that cover your contribution. Run commands from the repository
root unless a step says otherwise.

## Work on the theme

Start with a source checkout and Python 3.11 or newer, including its `venv`
module. Installing Tarn also installs its pinned Zensical 0.0.74 dependency.

Create and activate a virtual environment with the commands for your terminal:

=== "Linux / macOS (Bash)"

    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    ```

=== "Windows (PowerShell)"

    ```powershell
    py -3 -m venv .venv
    .\.venv\Scripts\Activate.ps1
    ```

Then install Tarn in editable mode so that the preview uses your source files:

```sh
python -m pip install -e .
zensical serve
```

Open the local address printed by Zensical to inspect the preview as you edit
documentation pages or theme files. Stop the server with Ctrl+C before running
other commands in that terminal.

With [Hatch](https://hatch.pypa.io/), use `hatch run doc:serve` to open the main
preview or `hatch run doc:example` to preview `examples/minimal-site/`.
Hatch creates the environment and installs the local theme in editable mode.
It also provides `hatch run doc:build` for a strict site build and
`hatch run check:all` for CSS and regression checks.

## Change a colour or size

Edit the relevant value in `design/tokens.json`, then regenerate the stylesheet:

```sh
python scripts/build_css.py
python scripts/build_css.py --check
```

The generator checks the configured text contrast pairs before writing
`src/zensical_tarn/assets/stylesheets/tarn.css`. If any pair fails, it leaves the
stylesheet untouched. With `--check`, it compares the generated result with the
existing file without writing, failing if the stylesheet is missing or stale.

Preview the affected pages in light and dark modes. Include the token file and
regenerated stylesheet together in your contribution. Consult the
[design sources](https://github.com/AxelVoitier/zensical-tarn/blob/main/design/README.md)
for the supplied tokens and artwork. To change only your own site's colours,
follow [Adjust a colour](../how-to/adjust-colours.md).

## After a Zensical upgrade

When upgrading the engine, follow
[Update Tarn to a new Zensical version](https://github.com/AxelVoitier/zensical-tarn/blob/main/UPGRADING_ZENSICAL.md).
That procedure covers release inspection, copied templates and licences,
installed-wheel checks, browser checks, screenshots and final local artifacts.
The template comparison below is one part of that process.

Tarn maintains three copied Zensical UI partials in
`src/zensical_tarn/partials/`: `nav-item.html`, `tabs-item.html` and
`copyright.html`. The navigation partials add Tarn attributes, and the copyright
partial adds the optional Tarn footer credit. Their Tarn additions call helpers
in `partials/tarn.html`.

When proposing a dependency upgrade, review the new upstream templates and
update the Zensical pin in `pyproject.toml`. Install that version in your local
environment, then reconcile the copied partials with it. Retain the upstream
attribution and licence notices.

Run the comparison against the installed theme and Zensical:

```sh
python scripts/check_upstream.py
```

To recover the upstream form for comparison, the script removes leading file
comments and the exact Tarn additions recorded in `scripts/check_upstream.py`.
Update that inventory when intentionally changing an addition. Any remaining
difference fails the check with a diff. The command works with an editable
installation and needs no network access.

A matching comparison confirms that the copied templates agree. To check the
upgraded theme's behaviour as well, run the package, configuration and browser
checks in the
[script guide](https://github.com/AxelVoitier/zensical-tarn/blob/main/scripts/README.md).

If you are extending a template for one documentation project, use
[local templates](../reference/configuration.md#local-templates) instead of
changing Tarn's copied partials.

## Choose checks for your change

For a documentation change, build the site and inspect the affected pages:

```sh
zensical build --strict --clean
```

A successful command writes the site to `site/`. For theme logic changes, also
run the regression tests:

```sh
python -m unittest discover -s tests -v
```

For changes to packaged files, configuration or templates, follow the
[script guide](https://github.com/AxelVoitier/zensical-tarn/blob/main/scripts/README.md).
It covers package builds, configuration fixtures, browser checks and screenshot
capture, including their extra dependencies.

The installed-theme checks, `check_package.py` and `check_config.py`, verify the
files that users receive in the distribution. They therefore require a built
wheel installed in place of the editable installation. A separate test
environment lets you check that wheel while keeping your editable preview.

For release preparation, use the complete procedure in the
[release guide](https://github.com/AxelVoitier/zensical-tarn/blob/main/RELEASING.md).
The documentation workflow builds and deploys the main site to GitHub Pages.
Package uploads are separate, explicit steps performed by the maintainer.

Git tags such as `v1.0.0` determine release versions through `hatch-vcs`, and
Hatch produces development versions between tags. At runtime, `__version__`
reads the installed distribution's metadata. Change the version through the
release process, without editing `__version__` or forcing a release version
through an environment variable.
