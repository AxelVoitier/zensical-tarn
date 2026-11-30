# Tarn maintenance

For local development, use the existing pyenv virtual environment named `tarn`.
Run commands with `PYENV_VERSION=tarn pyenv exec <command>` so they use that
environment even when the shell has not activated it. See
[scripts/README.md](scripts/README.md) for validation commands.

For a Zensical dependency update, read and follow
[UPGRADING_ZENSICAL.md](UPGRADING_ZENSICAL.md) before editing the pin. It covers
upstream templates and licences, installed-wheel checks, browser verification,
screenshots and final artifacts.

An engine update is local preparation. Publishing, deployment, tags, pushes and
remote workflow runs require separate user instructions. Preserve existing user
changes and keep ignored `ai-works/` planning documents private. The small public
`release-review.toml` file is required by tests and release checks.

For a package release, follow RELEASING.md and use
`hatch run release:prepare TAG`. The version comes from Git through hatch-vcs.
Do not hard-code it, override it through the environment, or promote archives
from an untagged checkout. Creating or moving real tags and uploading packages
remain separate maintainer decisions.

## Documentation changes

- Read the relevant documentation and specifications before changing public behaviour, interfaces or terminology.
- Keep documentation consistent with changes to public behaviour, configuration, interfaces, intended usage and agreed terminology.
- Use the installed Diátaxis `write-doc` skill in **update mode** for incremental documentation changes. Preserve the existing documentation architecture and classification. Do not initiate a documentation survey or planning workflow for routine maintenance.
- Apply the shared documentation voice when writing new content. Review the affected passages and their surrounding context before finishing, following the skill's editorial review instructions.
- Keep documentation changes proportional to the implementation changes. Preserve useful existing material and avoid unrelated rewrites.
- The documentation website uses Zensical. Make appropriate use of its authoring features, such as admonitions, content tabs and cross-references, where they improve understanding.
- If the documentation, specifications and implementation disagree, raise the specific discrepancy rather than assuming that the implementation defines the intended contract.

## Brain

If a relevant brain is available in the context, follow its instructions and check
its index and material tagged `lookups` before substantive work. Use it for project
decisions and lessons, and follow its save mode before recording anything. Use the
`lookups` tag for this project; register it under the brain's rules before first use.

## Committing

Stage only the changes for the task and propose a detailed commit message. Do not commit.

## Agent skills

### Issue tracker

Track issues and specs as local Markdown files under `ai-works/.scratch/<feature>/`.
Read `ai-works/docs/agents/issue-tracker.md` before creating or updating tickets.

### Triage labels

Use the five default triage roles.
Read `ai-works/docs/agents/triage-labels.md` when assigning triage status.

### Domain docs

Use a single-context layout.
Read `ai-works/docs/agents/domain.md` before exploring the codebase.
