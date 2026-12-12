---
status: accepted
date: 2026-12-12
---

# Support future Zensical 0.1.x patches by default

Tarn 1.1.0 declares `zensical~=0.1.0`: Zensical 0.1.0 and later patches below
0.2.0. The maintainer accepts the risk of future incompatibility despite the
absence of an upstream stability guarantee and the announced component-system
refactoring. This policy allows compatible upstream patches without requiring
a Tarn release for each one. The alternative was to cap support at the latest
verified patch; versions 0.1.0–0.1.6 have been tested.

## Compatibility boundaries

If a future Zensical patch breaks Tarn, publish a post-release of the affected
Tarn version with a narrowed dependency range. Publish the next Tarn version
with the required adaptations and a lower bound at the breaking Zensical patch,
retaining support for later patches in the same 0.1 series. Repeat this approach
at subsequent boundaries.

For example, if Zensical 0.1.7 introduces a breaking change:

| Tarn release | Zensical requirement |
| --- | --- |
| 1.1.0 | `~=0.1.0` |
| 1.1.0.post1 | `>=0.1.0,<0.1.7` |
| Next Tarn version | `~=0.1.7` |

The numbers in this example describe a hypothetical boundary, not a known
incompatibility. In the general rule, replace the final patch number with the
actual breaking version. `~=0.1.x` is shorthand here, not a valid requirement;
metadata must use a concrete patch number.

## Testing and releases

Whenever Zensical publishes a new version, review it and update all applicable
tests, including the package and browser CI matrices. Run the existing suites
against the new engine and its exact UI dependency, extending regression
coverage for relevant upstream changes. Keep the tested-version inventory
separate from the declared compatibility range.

If no breaking change is found and Tarn has no other changes to publish,
leave the added test coverage unreleased on `main`. A new upstream release
alone does not require a Tarn release.

## Accepted limits

A post-release adds corrected metadata for a new Tarn distribution; it cannot
alter the original 1.1.0 wheel. Existing installations, exact version pins and
lockfiles are not repaired automatically. A resolver may still select the
original broad-range release, including through backtracking. The maintainer
accepts these limits rather than treating a post-release as a universal repair.

This policy is a maintenance commitment, not evidence that future patches have
already passed the tests. See [PEP 440 compatible releases](https://packaging.python.org/en/latest/specifications/version-specifiers/#compatible-release)
for the meaning of `~=` and [pip dependency resolution](https://pip.pypa.io/en/stable/topics/dependency-resolution/#backtracking)
for candidate selection and backtracking.
