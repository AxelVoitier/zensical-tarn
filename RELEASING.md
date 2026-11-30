# Release Tarn

For an engine dependency change, first follow
[Update Tarn to a new Zensical version](UPGRADING_ZENSICAL.md).

Build and test an exact tagged source, upload its archives to TestPyPI, then
promote the same files to PyPI after review. The maintainer runs each upload
command. CI prepares and checks packages without package-upload credentials,
and documentation deployment is separate.

The commands use version `1.0.0` and tag `v1.0.0` as a worked release example.
That tag already exists, so do not create it again. For a later release, use its
version and tag consistently in commands, archive names, paths, package
specifiers and registry links. Select the engine dependency from that release's
tagged source, as explained in step 3.

## Prerequisites

Install [Hatch](https://hatch.pypa.io/latest/install/) to use the environments
defined in `pyproject.toml`. The `doc` environment installs the local theme for
previews, while the detached `check` environment runs CSS and regression checks.
Release preparation uses the detached `release` environment, with Python 3.12
and the pinned `release` dependency group. Hatch can install the required
interpreter if it is absent. The environment used for installed-wheel browser
checks also needs Playwright and Chromium, installed separately.

Release preparation needs a complete Git checkout with all tags and a clean
working tree. It rejects shallow history, modified tracked files, staged
changes and untracked files. Commit the release inputs, including this guide,
and ignore personal editor files instead of adding them to the release.
Keep build outputs under ignored `dist/`.

Use separate accounts and API tokens for [TestPyPI](https://test.pypi.org/) and
[PyPI](https://pypi.org/). Sign in, verify your email address, and complete any
required two-factor authentication setup. TestPyPI accounts can be removed when
its database is reset. Register again if your previous account no longer exists.

Create an API token under each account's settings and keep it in your password
manager or keyring. If `zensical-tarn` does not exist in your account yet, its
first upload needs an account-wide token. Replace that token with a
project-scoped token after the upload. Twine uses `__token__` as its username
and the API token as its password. Enter the token at Twine's prompt, never in
a committed file, command argument, GitHub issue or chat message.

See the [TestPyPI guide](https://packaging.python.org/en/latest/guides/using-testpypi/)
and [PyPI token instructions](https://docs.pypi.org/publishing/publishing-to-pypi/#using-an-api-token).

## Agreed package settings

| Item | Decision |
| --- | --- |
| Original Tarn code, documentation and design assets | Apache License 2.0. No additional branding restrictions. Standard trademark exclusions apply. |
| Public author and copyright holder | Axel Voitier. |
| Bundled third-party templates | MIT, with full upstream text and attribution retained. |
| Font delivery | Google Fonts by default, with documented self-hosting. |
| Repository | https://github.com/AxelVoitier/zensical-tarn |
| Documentation | https://axelvoitier.github.io/zensical-tarn/ |
| Release version/date | `1.0.0` in this worked example. No release date is assigned until publication. |

`release-review.toml` records these package decisions, while each upload requires
the maintainer's separate authorisation. Package metadata uses
`Apache-2.0 AND MIT` to describe the distribution's original Apache-licensed
material and MIT-derived templates. It does not offer a choice of licences for
all files.

## Licence review

The licence review distinguishes Tarn's distributed files from assets supplied
by its dependency. The wheel contains Tarn's own Python, CSS, configuration and
templates, plus three modified Zensical UI partials. The source archive also
contains docs, examples, design assets and screenshots. Zensical is installed
separately and retains its own licences, including ISC terms for the referenced
Lucide icons. Neither Tarn archive bundles font binaries, Zensical's JavaScript
or its icon library.

The [Apache 2.0 terms](https://www.apache.org/licenses/LICENSE-2.0) permit use,
modification and redistribution, including commercial use. Redistribution
requires the licence and applicable notices, and modified files must carry
change notices. These duties do not require users to publish their documentation
or application source. The copied UI templates retain the full MIT text in
`LICENSES/zensical-ui.MIT.txt`, checked against Zensical UI tag `v0.0.41`.
MIT and ISC appear in the Apache Software Foundation's
[compatible third-party licence list](https://www.apache.org/legal/resolved.html#category-a).

Tarn copies the licence texts and NOTICE into generated sites under
`assets/licenses/tarn/`. Keep these files when distributing sites, regardless of
whether the optional footer credit is shown.

If a root licence or NOTICE changes, update its counterpart in
`src/zensical_tarn/assets/licenses/tarn/`. The release check rejects stale copies.

Both Atkinson families use SIL OFL 1.1, as verified in the Google Fonts
[Next](https://github.com/google/fonts/blob/main/ofl/atkinsonhyperlegiblenext/OFL.txt)
and [Mono](https://github.com/google/fonts/blob/main/ofl/atkinsonhyperlegiblemono/OFL.txt)
sources. Redistributing those font files requires their OFL copyright and
licence notices, as retained in the self-hosting instructions. OFL does not
relicense documents or screenshot text, and no font files are relicensed as Apache.

This review covers the files distributed by Tarn and the directly referenced
assets. The original design export is retained as supplied. Adopting a licence
does not independently establish the provenance of AI-assisted artwork.

## Supported environment

- Zensical is pinned to `0.0.74`, and the copied partials are checked against that
  installed version. MkDocs itself is not a supported engine.
- Python 3.11 or newer is required. The configured CI matrix covers 3.11–3.15.
  Local verification results are reported separately from CI configuration.
  Local checks on 3 November 2026 passed all 16 regression tests, installed-wheel
  documentation/example builds and configuration checks on Python 3.11.13,
  3.12.11, 3.13.5, 3.14.8 and 3.15.0 with Zensical 0.0.74 and UI 0.0.41.
  The isolated archive builds and browser checks used Python 3.14.8.
- The package follows the system colour preference by default. Tarn's own
  documentation deliberately starts light and retains the palette toggle.
- Fonts currently load from Google Fonts. Projects can disable loading or
  self-host them as described in the documentation.
- Zensical currently copies Python package internals into generated sites.
  The documented project-level exclusion workaround removes them. The package
  check reproduces this limitation and verifies the workaround.

## 1. Tag the reviewed source, then prepare its archives

Git supplies the package version through `hatch-vcs`. A clean `v1.0.0` tag gives
version 1.0.0, while a checkout between tags gives a development version. At
runtime, `__version__` reads the installed metadata rather than a hard-coded
release number. `CHANGELOG.md` describes the intended release.

Review and commit all release inputs. Run the checks before creating a tag:

```bash
hatch run check:all
hatch run doc:build
git status --short
```

For a new release, approve the commit before creating and pushing its annotated
tag. The following commands illustrate that step for `v1.0.0`. Since that tag
already exists, use an unused version for a new release, or skip tag creation
when working with the existing tag:

```bash
git tag -a v1.0.0 -m "Tarn 1.0.0"
git push origin main
git push origin v1.0.0
```

You run these commands yourself. They publish the commit and tag to GitHub
without uploading a package. Give each release its own commit, even if only the
changelog changes, because multiple version tags on one commit make VCS version
inference ambiguous and preparation rejects them.

Keep the reviewed source identifiable: configure a GitHub tag ruleset for `v*`
to restrict tag updates and deletion, and do not move a tag after its release
files are reviewed or uploaded. The release report also records the commit and
tree so that the source remains identifiable if a ref changes.

There are two ways to prepare the tagged artifacts.

For local preparation, check out the tag in a separate worktree. This leaves
your working branch available for development:

```bash
git worktree add --detach ../zensical-tarn-v1.0.0 v1.0.0
cd ../zensical-tarn-v1.0.0
hatch run release:prepare v1.0.0
```

The command writes one wheel, one source archive and `release-report.json` to
`dist/v1.0.0/`. It requires a new output directory and an existing tag that
resolves to a clean HEAD. Version overrides are rejected.

Preparation checks reproducibility by cloning the tagged source into two
different temporary paths. Each build produces an sdist, then builds its wheel
from that sdist without Git metadata. Both builds use the pinned backend
toolchain and the source commit's timestamp as `SOURCE_DATE_EPOCH`, and the two
pairs of archives must match byte for byte. The report records the tag name and
object, commit, tree, timestamp, Python version, platform, build tool versions
and artifact hashes. Preparation performs no upload.

Install that wheel in a separate environment before checking the rendered site:

```bash
python -m pip install dist/v1.0.0/zensical_tarn-1.0.0-py3-none-any.whl playwright
python -m playwright install chromium
python scripts/check_package.py
python scripts/check_config.py
python scripts/check_browser.py --artifacts browser-artifacts
hatch run release:check --dist dist/v1.0.0 --tag v1.0.0
```

For CI preparation, run Actions → Release preparation from the reviewed workflow
on `main`, with `v1.0.0` as its tag input. The input selects the actual source tag
once, then freezes its commit for every matrix and browser checkout. The final
job checks out that same commit and requires the tag to still point to it. It
reproduces both archives twice, and requires them to match the tested Python 3.12
artifacts. A mismatched tag, dirty source, differing build, or differing tested
archive fails preparation.

After all jobs pass, download the `release-dist` and `release-report` artifacts.
Extract their contents into `dist/v1.0.0/`. Upload only these approved files.
The intermediate `dist` artifact is the matrix result used for comparison.
No workflow uploads to either package index or creates a tag.

### Reproduce an earlier build

Use the recorded tag and Python version with the same dependency group and a
new output directory:

```bash
hatch run release:prepare v1.0.0 --output dist/reproduced-v1.0.0
```

Compare both hashes with the original report. Preparation establishes that two
independent builds agree under the recorded toolchain, so use the recorded
versions when reproducing a release. It does not promise identical output under
arbitrary Python, operating system or build-tool versions. Update the pinned
group deliberately, together with its matching `build-system.requires` pins.

The package-build toolchain covers the tools that produce the archives. Runtime
dependencies and font downloads sit outside it. Its pinned packages come from
the configured package index, so this is neither an air-gapped build nor a
dependency lock with download hashes.

## 2. Upload to TestPyPI

Before running this command, review the two filenames and the TestPyPI account.
This command uploads only to TestPyPI:

```bash
python -m twine upload --repository-url https://test.pypi.org/legacy/ --username __token__ dist/v1.0.0/zensical_tarn-1.0.0-py3-none-any.whl dist/v1.0.0/zensical_tarn-1.0.0.tar.gz
```

At the password prompt, enter your TestPyPI API token. Open
[the TestPyPI project](https://test.pypi.org/project/zensical-tarn/1.0.0/).
Inspect the README, images, links, author, licences, dependencies, and uploaded files.

TestPyPI and PyPI are independent registries, so testing version 1.0.0 on
TestPyPI neither publishes nor reserves it on PyPI. Using the final version on
TestPyPI lets you test the exact files intended for promotion.

If a test upload needs changes, stop this promotion sequence. Uploaded filenames
cannot be reused, even after deletion, so further tests need a new candidate
version such as `1.0.0rc1`. Tag that source as `v1.0.0rc1` and use matching
archives and commands, keeping existing tags unchanged.

When returning to 1.0.0, repeat the full checks and record new hashes. If
TestPyPI already contains that version, revised final files need a separate
review before PyPI upload. They cannot replace the earlier TestPyPI files and
must not be described as the same tested archives.

## 3. Install the TestPyPI release in a fresh environment

Use a separate environment so the checkout and an earlier installation cannot
hide missing package files. Install the Zensical version pinned by the release
tag: the `v1.0.0` example below uses `0.0.73`, while the current checkout pins
`0.0.74`. For a later release, read the dependency in that tag's `pyproject.toml`
and use it here.

On macOS or Linux:

```bash
python -m venv /tmp/tarn-testpypi-1.0.0
/tmp/tarn-testpypi-1.0.0/bin/python -m pip install --index-url https://pypi.org/simple/ "zensical==0.0.73"
/tmp/tarn-testpypi-1.0.0/bin/python -m pip install --index-url https://test.pypi.org/simple/ --no-deps "zensical-tarn==1.0.0"
/tmp/tarn-testpypi-1.0.0/bin/python -m pip check
/tmp/tarn-testpypi-1.0.0/bin/python scripts/check_package.py
/tmp/tarn-testpypi-1.0.0/bin/python scripts/check_config.py
```

On Windows, use the environment's `Scripts/python.exe` instead of `bin/python`.
The installation sequence fetches Zensical from PyPI first, then only Tarn from
TestPyPI. This makes the test package's source explicit and avoids resolving
dependencies across two indexes. The installed-wheel checks build the main
documentation and minimal example outside the checkout. Inspect their output
and try the theme yourself.

Compare the installed or downloaded wheel's SHA-256 hash with
`release-report.json` before promotion. Download the tested wheel with:

```bash
python -m pip download --index-url https://test.pypi.org/simple/ --no-deps --only-binary=:all: --dest dist/testpypi-download "zensical-tarn==1.0.0"
```

Calculate its hash with `python -m pip hash` and compare it with the report's
wheel hash. PyPI's file details also show hashes for both uploaded archives.

## 4. Upload the reviewed files to PyPI

Promotion uses the exact archives that passed TestPyPI installation and site
checks. Before proceeding, review their filenames, hashes, version and release
commit, together with the production account. If the source changes, build and
review a new set of archives before uploading.

The source tag already exists from step 1. Confirm that it still resolves to
the report's commit. Do not create or move it at upload time. A GitHub release
can be created separately from that same tag.

The following command publishes to the real PyPI. The maintainer runs it as a
separate decision after the test release:

```bash
python -m twine upload --repository-url https://upload.pypi.org/legacy/ --username __token__ dist/v1.0.0/zensical_tarn-1.0.0-py3-none-any.whl dist/v1.0.0/zensical_tarn-1.0.0.tar.gz
```

At the password prompt, enter your production PyPI API token. Upload the tested
archives without rebuilding them. If a filename collides with an earlier
upload, investigate it rather than hiding it with `--skip-existing`.
Uploaded filenames cannot be replaced, even after deletion. See
[PyPI's filename policy](https://docs.pypi.org/publishing/troubleshooting/#why-am-i-getting-a-filename-or-contents-already-exists-or-filename-has-been-previously-used-error).

## 5. Confirm the production release

Open [the PyPI project](https://pypi.org/project/zensical-tarn/1.0.0/). Compare its
file hashes with the reviewed report. In another fresh environment, install
`zensical-tarn==1.0.0` from PyPI, run `python -m pip check`, and repeat the
installed-theme checks from step 3 with that environment's Python interpreter.

Keep the release commit, tag, archives, report, and registry links together.
Record the publication date once the upload succeeds.

## Workflow behaviour

| Workflow | Automatic runs | Manual runs |
| --- | --- | --- |
| Package checks (`check.yml`) | Pushes to `main` affecting package inputs, examples, design assets, screenshots, scripts, tests, or its workflow files. | Available directly and called in full by Release preparation. |
| Documentation (`docs.yml`) | Pushes to `main` affecting documentation, site configuration, theme source, package metadata, or its workflow file. | Available on `main` to build and deploy the site to GitHub Pages. |
| Release preparation (`release-preparation.yml`) | None. | Requires an existing tag, checks that exact source, reproduces its archives twice and compares them with the tested archives. |

Documentation-only changes run the docs build without the full Python matrix
or browser checks. Changes to administrative notes such as `HANDOFF.md`,
`PACKAGE_REVIEW.md`, and this guide do not start automatic runs. Manual and
reusable calls bypass the push path filters and run their complete workflow.

Each workflow cancels older runs within its concurrency group. Release
preparation groups runs by the selected tag, documentation groups them by branch
ref, and package checks group them by the calling workflow and selected ref.
The separate package-check groups keep release preparation from cancelling
itself or an ordinary package-check run. Jobs also have time limits. All jobs
use GitHub-hosted Ubuntu runners, with browser checks on Chromium and Python 3.12.

Package and release checks produce downloadable archives, browser screenshots,
and reports. They do not upload to PyPI or TestPyPI or create GitHub releases.
The separate Documentation workflow deploys the main site to GitHub Pages.
Package uploads remain the maintainer's explicit commands in steps 2 and 4.
An untagged build or the older `dist/1.0.0` preparation output is not a release
candidate under this procedure. Prepare fresh tagged archives.

## Pull requests and workflow security

The workflows follow the owner's preference to review contributions before
executing them automatically. Building and testing runs a contribution's
Python, build hooks, templates and scripts, so a read-only token cannot make
that code harmless. Automatic runs are therefore limited to pushes to `main`.
There are no `pull_request`, `pull_request_target` or `workflow_run` triggers,
and pushing a contributor branch does not start these workflows.

Review contributions before merging them into `main` or starting a manual run
on their branch. A manual release-preparation run uses the selected branch's
workflow definition but checks out the tag input for all source builds, so
review both the workflow and the selected tag. The workflow requires an
existing tag and never creates one.

Permissions reflect each workflow's responsibilities. Package and release
workflows request only `contents: read`, and the documentation build also reads
Pages configuration. The separate documentation deployment job requests
`pages: write` and `id-token: write`, restricted to `main` and the `github-pages`
environment. None of these workflows uses package-upload credentials.

Checkout does not persist Git credentials. External actions are pinned to
verified commits from their official repositories, and the selected tag enters
the shell through a quoted environment variable. Update action pins deliberately
after reviewing upstream changes. These measures reduce risk without proving
that dependencies or merged code are free of malware. See GitHub's
[secure-use guidance](https://docs.github.com/en/actions/reference/security/secure-use).

Repository settings provide controls beyond these YAML files. In GitHub
settings, protect `main`, require review of workflow changes and require approval
for workflows from all outside contributors. Those settings have not been
changed here. The current YAML files neither enforce them nor prevent a
contribution from proposing new workflows, so disabling the existing PR triggers
does not impose a repository-wide ban on future PR workflows.

If uploads later move into CI, use
[PyPI Trusted Publishing](https://docs.pypi.org/trusted-publishers/using-a-publisher/)
with a dedicated environment and a manual approval step. Configure separate
publishers for TestPyPI and PyPI, and review the repository's available environment
protection rules before relying on them. This procedure installs no
package-upload workflow.

The metadata format follows the
[Python Packaging User Guide](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/#license-and-license-files).
