# Package checks

For an engine dependency update, follow the complete
[Zensical upgrade procedure](../UPGRADING_ZENSICAL.md). The commands below
describe individual checks rather than the full upgrade sequence.

Use Python 3.11 or newer in a virtual environment. From the repository root:

```bash
python -m pip install "pip>=25.1"
python -m pip install --group package-checks build
python scripts/build_css.py --check
python -m unittest discover -s tests -v
python -m build
python -m twine check --strict dist/*
python -m pip install --force-reinstall dist/*.whl
python scripts/check_package.py
python scripts/check_config.py
```

Use an empty `dist/` directory for a new build. By default, `python -m build`
creates a source archive and builds the wheel from that archive. The package
check requires a wheel installation outside the checkout; an editable install
does not verify which files would reach users.

CI runs these checks on Python 3.11, 3.12, 3.13, 3.14, and 3.15 for relevant
pushes to `main`, release tags, pull requests, or when invoked manually.
The shared `release-tools.yml` preflight must pass before the package build.
It installs the managed Python pin and launches both release tools from the
committed `.github/release-tools/` manifest and uv lock, using locked, wheel-only
installations. An incompatible pin, inconsistent manifest and lock, or missing
compatible wheel fails the preflight. The release
also requires this unprivileged check before TestPyPI publication; post-upload
byte and provenance checks still run. Documentation-only branch pushes run the docs
workflow instead of package CI. Release tags still run package CI. New runs cancel older runs on the same branch.
The manual release
preparation workflow calls the same checks and inspects the tested Python 3.12
artifacts without publishing them. The documentation workflow deploys the main
site to GitHub Pages. See the [release guide](../RELEASING.md) for package checks
and the separate, manual TestPyPI and PyPI upload steps.
Its workflow file is `.github/workflows/release-preparation.yml`. It checks out
an existing Git tag, checks that exact source across the matrix, and requires
two independent release builds to match the tested archives byte for byte.
Review a
branch's code and workflows before manually running checks on it; builds and
tests execute that code. See the guide's security section for repository settings
that need separate configuration on GitHub.

`python scripts/check_release.py --report release-report.json` checks local
archives and reports unresolved release decisions. Add `--strict` to fail on
those decisions and placeholder URLs as well as artifact errors. `--tag v1.0.0`
requires that existing tag at a clean HEAD, checks its version and records the
commit and tree. It never creates a tag or uploads a package.

Use `hatch run release:prepare v1.0.0` for the complete release preparation. The
detached Python 3.12 environment uses the pinned `release` dependency group.
The script requires a clean, complete Git checkout at the tag, builds from two
independent clones, and compares both archive hashes. It records the toolchain,
Python version, source commit, tree, timestamp and hashes in
`dist/v1.0.0/release-report.json`. Existing output directories are refused.
`--tested-dist` additionally compares the artifacts from the CI matrix.

The main preview commands are `hatch run doc:serve`, `hatch run doc:example`,
and `hatch run doc:build`. Use `hatch run check:all` for the CSS and regression
checks. The detached check environment needs no third-party Python packages;
the tag tests require Git on PATH. `hatch run release:check --dist dist/v1.0.0 --tag v1.0.0`
rechecks existing tagged archives without building or uploading them.

## Standalone source archives

The source archive supports wheel builds, CSS regeneration and the regression
suite outside a Git checkout. Its compressed size must be at most 1 MiB
(1,048,576 bytes). It contains the theme, generated CSS, token source, scripts,
tests, licences and metadata. Three small documentation pages remain as test
inputs. Full documentation, examples, screenshots and design exports are
available from the repository.

Extract the archive into a new directory, then run these commands there:

```bash
python -m build --wheel
python scripts/build_css.py
python scripts/build_css.py --check
python -m unittest discover -s tests -v
```

Install `build` in your Python environment first. It installs the declared
backend requirements in an isolated build environment. The archive's generated
`PKG-INFO` retains the tag-derived version; no version override or Git checkout
is needed. The regression suite uses the standard library and needs Git on PATH
for tests that create temporary repositories. Missing test inputs fail the suite.

Full-site, browser and official tagged release preparation checks require the
repository. `check_release.py` checks README images against the frozen checkout
without HTTP requests or requiring images in the source archive. It also rejects
oversized source archives, excluded content and missing or changed source inputs.
Its report records archive hashes, byte counts and the complete source member list.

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
to select an existing Chromium installation. Rebuild the documentation afterwards to include the refreshed images. Logo exports are maintained separately from the documentation screenshots.

## Upstream template overrides

`check_upstream.py` compares the installed Tarn navigation and copyright
overrides with the templates located by `zensical_ui.get_theme_dir()`. It removes only the leading
file comments and Tarn's documented additions. Missing additions and any other
differences fail with a diff. It needs no network access.

Tarn supports `zensical~=0.1.0`, including future 0.1.x patches by policy.
The verified engine/UI pairs are:

| Zensical | Zensical UI |
| --- | --- |
| 0.1.0 | 0.0.41 |
| 0.1.1–0.1.2 | 0.0.42 |
| 0.1.3 | 0.0.43 |
| 0.1.4–0.1.5 | 0.0.44 |
| 0.1.6 | 0.0.45 |
| 0.1.7 | 0.0.46 |

The three copied partial bodies match every UI version in this table. The
retained MIT licence also matches each tagged UI licence. Future patches are
supported by default, with compatibility corrections published if needed.
For every new Zensical release, update all applicable tests and CI matrices.
If it passes and Tarn has no other changes to publish, keep the added coverage
on `main` without making a release.

The templates and browser assets ship in that separate UI package. When a new
Zensical release appears, review its templates and run all applicable package
and browser checks. Change the dependency constraint when a compatibility
boundary requires it.
A matching template comparison alone does not establish browser compatibility.

## Configuration and browser checks

`check_config.py` builds fixtures for independent decoration switches, translated
labels, custom section mappings, nested sections, direct pages, flat URLs,
sidebar navigation, disabled/custom fonts, palette replacement, and a local
template override. It uses the installed theme's real MiniJinja templates.

The section alias map is defined only in `partials/tarn.html`. Both navigation
partials and the badge call its helpers; generated CSS selects the resulting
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
With UI 0.0.46 the checks also open the drawer and search by keyboard, verify
that the closed drawer is inert, and check that Escape returns focus to the
drawer button. Earlier UIs use clickable labels for mobile controls.
The script saves screenshots and a JSON report. External requests are blocked, so these
checks do not establish the appearance of downloaded Google fonts. Use
`--executable /path/to/chromium` to select an existing Chromium installation.

The browser job also runs before publication. These regression checks do not
establish full accessibility conformance.

## Generated site contents

`check_package.py` copies the documentation and example into a temporary
directory and builds them in strict mode using the installed wheel. It checks
the actual stylesheet link and copied CSS, four navigation tab attributes,
the how-to badge, and generated output for package internals.

Zensical 0.1.0–0.1.7 copy theme files into generated sites, including
`__init__.py`, `__pycache__/__init__.cpython-<version>.pyc`, and
`mkdocs_theme.yml`. The check reports these exact known paths for the unmodified
minimal example and fails on additional Python or YAML files. They are a known
output limitation, not a clean-output pass.

The following **project-level** setting removes those files:

```toml
[project.plugins.exclude]
glob = ["__init__.py", "__pycache__/*", "mkdocs_theme.yml"]
```

Merge these patterns into an existing exclusion configuration if necessary.
They also exclude documentation assets with these paths. This repository's
documentation uses the setting; the minimal example keeps a plain theme
selection so the check continues to reproduce the original behaviour. The check
also rebuilds that example with the exclusions and requires clean output from
both this build and Tarn's documentation.

The original investigation used the tagged Zensical 0.0.72 source below.
The same output limitation and exclusion workaround are verified by the
installed-wheel checks with every Zensical release from 0.1.0 through 0.1.7:

- [Theme directory discovery](https://github.com/zensical/zensical/blob/v0.0.72/python/zensical/config.py)
  uses the entry point module's `__file__`. Moving files to a normal subpackage
  would leave another Python initializer in the theme directory.
- [Resource exclusion](https://github.com/zensical/zensical/blob/v0.0.72/crates/zensical/src/compat/mkdocs/plugin/exclude.rs)
  filters effective assets, including theme resources. The project-level
  workaround was verified with a built wheel.

The packaged theme's defaults are merged into `project.theme`, so they cannot
set `project.plugins.exclude` for consuming projects. There is no automatic
package-level fix in this batch. Avoid altering Python module metadata or
monkey-patching Zensical to change its asset handling.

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
