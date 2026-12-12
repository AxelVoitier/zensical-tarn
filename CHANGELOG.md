# Changelog

## [1.1.0]

- Support the Zensical 0.1.x series (`zensical~=0.1.0`), including future patches by default; verify versions 0.1.0–0.1.6.
- Verify the existing navigation and copyright overrides against Zensical UI 0.0.41–0.0.45; no template rebase is needed.
- Test every reviewed engine in package and browser CI. Keep passing coverage updates on main without a release when there are no other changes to publish.
- Record the compatibility policy, including post-release range corrections when an upstream patch breaks Tarn.
- Refresh documentation screenshots with Zensical 0.1.6.

## [1.0.1]

- Update the pinned Zensical engine to 0.0.74 and verify the copied partials against UI 0.0.41.
- Refresh documentation screenshots for Zensical 0.0.74.
- Read upstream templates from the separate `zensical-ui` package in maintenance checks.
- Keep the source archive under 1 MiB while retaining the inputs needed to build the wheel, regenerate CSS, and run regression tests.
- Adopt the Secure Release Kit to verify that the release wheel matches the wheel tested in CI and publish build attestations and a software bill of materials.

## [1.0.0]

- Initial release of Tarn, a Diátaxis-aware theme for Zensical with light and dark colour schemes.
