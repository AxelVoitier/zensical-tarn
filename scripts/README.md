# Package checks

This guide describes Tarn's package, configuration and browser checks. For the
sequence required when changing the engine dependency, follow the
[Zensical upgrade procedure](../UPGRADING_ZENSICAL.md).

Use Python 3.11 or newer in a virtual environment. From the repository root:

```bash
python -m pip install "pip>=25.1"
python -m pip install --group release
python scripts/build_css.py --check
python -m unittest discover -s tests -v
python -m build
python -m twine check --strict dist/*
python -m pip install --force-reinstall dist/*.whl
python scripts/check_package.py
python scripts/check_config.py
```

Start with an empty `dist/` directory so that the commands select only the new
archives. By default, `python -m build` creates a source archive and builds the
wheel from it. Installing that wheel outside the checkout lets the package
check verify the files users receive. An editable installation cannot establish
the contents of a distribution.

CI runs these checks on Python 3.11–3.15 for relevant pushes to `main` and on
manual invocation. PRs and contributor branch pushes do not trigger automatic
checks. Changes confined to the website's documentation run the documentation
workflow, which deploys the main site to GitHub Pages. New runs cancel older
runs in the same workflow concurrency group.

The manual Release preparation workflow, defined in
`.github/workflows/release-preparation.yml`, checks an existing Git tag across
the same matrix. It then requires two independent release builds to match the
tested Python 3.12 archives byte for byte. Preparation produces artifacts for
review, with uploads left to the maintainer. The [release guide](../RELEASING.md)
describes the separate TestPyPI and PyPI upload steps and the repository settings
needed on GitHub. Before manually checking a branch, review its code and
workflows because builds and tests execute that code.

`python scripts/check_release.py --report release-report.json` checks local
archives and reports unresolved release decisions separately from artifact
errors. Add `--strict` to fail on those decisions and placeholder URLs as well.
With `--tag v1.0.0`, it requires a clean checkout at that existing tag, checks the
version, and records the commit and tree. The command performs local checks
without creating a tag or uploading a package.

Use `hatch run release:prepare v1.0.0` for the complete release preparation. The
detached Python 3.12 environment uses the pinned `release` dependency group.
The script requires a clean, complete Git checkout at the tag. It builds from
two independent clones and compares the hashes of both archive pairs, recording
the toolchain, Python version, source commit, tree, timestamp and hashes in
`dist/v1.0.0/release-report.json`. Existing output directories are refused.
`--tested-dist` additionally compares the artifacts from the CI matrix.

For previews, use `hatch run doc:serve` for the main site and
`hatch run doc:example` for the minimal example. `hatch run doc:build` builds the
main site in strict mode. `hatch run check:all` runs the CSS and regression
checks in a detached environment that needs no third-party Python packages,
although the tag tests require Git on PATH. To recheck existing tagged archives
without building or uploading them, run
`hatch run release:check --dist dist/v1.0.0 --tag v1.0.0`.

## Generated CSS

`build_css.py --check` runs the contrast checks and compares the generated result
with the committed stylesheet without writing to it. Missing or stale CSS fails
the check. Run `python scripts/build_css.py` to regenerate it after a token change.
Neither mode writes CSS if a contrast check fails.

To refresh the rendered documentation images after regenerating CSS, install
the updated wheel, then run:

```bash
python scripts/capture_screenshots.py
```

This requires Playwright, Chromium, and internet access for the configured
Google fonts. It refreshes `screenshots/site/`, `screenshots/components/`, and
the screenshots embedded in `docs/assets/screenshots/`. Use `--executable`
to select an existing Chromium installation. Rebuild the documentation and
source archive afterwards to include the refreshed images. Logo exports are
maintained separately from the documentation screenshots.

## Upstream template overrides

`check_upstream.py` compares the installed Tarn navigation and copyright
overrides with the templates located by `zensical_ui.get_theme_dir()`. To recover
the upstream form, it removes the leading file comments and Tarn's documented
additions. A missing addition or any remaining difference fails the check with
a diff. The comparison needs no network access.

Tarn pins Zensical to 0.0.74, which depends on `zensical-ui==0.0.41`.
The templates and browser assets ship in that separate UI package. To support
another Zensical release, review its templates, update the dependency constraint,
and run the package checks with that version. Template agreement establishes
only part of compatibility, so browser checks are also needed.

## Configuration and browser checks

`check_config.py` builds fixtures for independent decoration switches, translated
labels, custom section mappings, nested sections, direct pages, flat URLs,
sidebar navigation, disabled/custom fonts, palette replacement, and a local
template override. It uses the installed theme's real MiniJinja templates.

The section alias map is defined only in `partials/tarn.html`. Both navigation
partials and the badge call its helpers, and generated CSS selects the resulting
`data-tarn-type` values. New aliases do not require CSS changes.

For browser checks, install Playwright and Chromium in the test environment:

```bash
python -m pip install playwright
python -m playwright install chromium
python scripts/check_browser.py --artifacts browser-artifacts
```

The script runs a local HTTP server and checks light/dark appearances at mobile,
tablet, and desktop widths, drawer opening/closing, keyboard focus, search,
content tabs, font settings, named palette colours, and project CSS overrides.
It saves screenshots and a JSON report. External requests are blocked, so these
checks do not establish the appearance of downloaded Google fonts. Use
`--executable /path/to/chromium` to select an existing Chromium installation.

The release preparation workflow includes the browser job. Its regression
checks cover the listed interactions, without establishing full accessibility
conformance.

## Generated site contents

`check_package.py` copies the documentation and example into a temporary
directory and builds them in strict mode using the installed wheel. It checks
the actual stylesheet link and copied CSS, four navigation tab attributes,
the how-to badge, and generated output for package internals.

Zensical 0.0.74 copies theme files into generated sites, including
`__init__.py`, `__pycache__/__init__.cpython-<version>.pyc`, and
`mkdocs_theme.yml`. The check reports these exact known paths for the unmodified
minimal example and fails on additional Python or YAML files. That build records
the known output limitation. Clean output is required in the builds described
below.

The following **project-level** setting removes those files:

```toml
[project.plugins.exclude]
glob = ["__init__.py", "__pycache__/*", "mkdocs_theme.yml"]
```

Merge these patterns into an existing exclusion configuration if necessary.
They also exclude documentation assets with these paths. This repository's
documentation uses the setting. The minimal example keeps a plain theme
selection so the check continues to reproduce the original behaviour. The check
also rebuilds that example with the exclusions and requires clean output from
both this build and Tarn's documentation.

The original investigation used the tagged Zensical 0.0.72 source below.
The same output limitation and exclusion workaround are verified by the
installed-wheel checks with Zensical 0.0.74:

- [Theme directory discovery](https://github.com/zensical/zensical/blob/v0.0.72/python/zensical/config.py)
  uses the entry point module's `__file__`. Moving files to a normal subpackage
  would leave another Python initializer in the theme directory.
- [Resource exclusion](https://github.com/zensical/zensical/blob/v0.0.72/crates/zensical/src/compat/mkdocs/plugin/exclude.rs)
  filters effective assets, including theme resources. The project-level
  workaround was verified with a built wheel.

The packaged theme supplies defaults under `project.theme`, while the exclusion
plugin belongs to the consuming project's configuration. Each site therefore
needs to set these exclusions itself. Keep the workaround in that configuration
rather than altering Python module metadata or monkey-patching Zensical's asset
handling.

## Python maintenance checks

Use an environment with the built Tarn wheel, Playwright, Ruff and Pyright
installed. `pyrightconfig.json` checks every Python source file in strict mode
against the minimum supported Python version, 3.11. Point Pyright at the same
interpreter that has the check scripts' dependencies installed.

The following commands use Axel's global Ruff configuration. Replace the config
path if your settings are stored elsewhere:

```bash
python -m pip install ruff pyright playwright
ruff format --config "$HOME/.config/ruff/ruff.toml" --target-version py311 scripts tests src
ruff check --config "$HOME/.config/ruff/ruff.toml" --target-version py311 --extend-ignore COM812 scripts tests src
pyright --pythonpath "$(python -c 'import sys; print(sys.executable)')"
python -m unittest discover -s tests -v
python scripts/build_css.py --check
```

`COM812` is excluded because it conflicts with Ruff's formatter. The source files
explain their other lint exceptions. These preserve existing control flow,
inline validation messages, command-line output, literal CSS and fixture data,
and unittest assertions. The two HTTP handlers retain their original positional
no-op overrides, with a specific Pyright exception for the inherited keyword
signature. Do not use automatic fixes that extract functions, replace loops or
lambdas, or change the test framework as part of a formatting pass.
