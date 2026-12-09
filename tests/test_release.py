# Copyright 2026 Axel Voitier
#
# spell-checker:ignore gpgsign
# Keep the existing unittest framework and scripts-path bootstrap.
# ruff: noqa: PT009, PT027, INP001, E402
# Tests create local Git fixtures and exercise errors without changing the real checkout.
# ruff: noqa: S603, S607
"""Regression checks for the tag and artifact boundaries of a release."""

import io
import shutil
import subprocess
import sys
import tarfile
import unittest
import zipfile
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
from check_release import git, inspect_archives, verify_tag


class ReleaseTagChecks(unittest.TestCase):
    def setUp(self) -> None:
        """Create an independent repository with an annotated release tag."""
        self.directory = TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name) / 'source'
        self.root.mkdir()
        git(self.root, 'init', '--quiet')
        git(self.root, 'config', 'user.name', 'Tarn tests')
        git(self.root, 'config', 'user.email', 'tarn-tests@example.invalid')
        git(self.root, 'config', 'commit.gpgsign', 'false')
        git(self.root, 'config', 'tag.gpgsign', 'false')
        (self.root / 'content.txt').write_text('tagged content\n', encoding='utf-8')
        git(self.root, 'add', 'content.txt')
        git(self.root, 'commit', '--quiet', '-m', 'Fixture')
        git(self.root, 'tag', '-a', 'v1.0.0', '-m', 'Fixture release')

    def test_existing_tag_records_exact_commit_and_tree(self) -> None:
        """Resolve annotated tags to their source commit, not the tag object."""
        result = verify_tag(self.root, 'v1.0.0', '1.0.0')
        self.assertEqual(result['commit'], git(self.root, 'rev-parse', 'HEAD'))
        self.assertEqual(result['tag_object'], git(self.root, 'rev-parse', 'refs/tags/v1.0.0'))
        self.assertNotEqual(result['tag_object'], result['commit'])
        self.assertEqual(result['tree'], git(self.root, 'rev-parse', 'HEAD^{tree}'))
        self.assertEqual(
            result['source_date_epoch'],
            int(git(self.root, 'show', '-s', '--format=%ct')),
        )

    def test_missing_tag_and_wrong_commit_are_rejected(self) -> None:
        """Reject text-only tags and tags on another commit."""
        with self.assertRaises(subprocess.CalledProcessError):
            verify_tag(self.root, 'v2.0.0', '2.0.0')
        (self.root / 'content.txt').write_text('later content\n', encoding='utf-8')
        git(self.root, 'commit', '--quiet', '-am', 'Later commit')
        with self.assertRaisesRegex(ValueError, 'checked-out commit'):
            verify_tag(self.root, 'v1.0.0', '1.0.0')

    def test_staged_unstaged_and_untracked_changes_are_rejected(self) -> None:
        """Exclude every kind of uncommitted source from release preparation."""
        (self.root / 'content.txt').write_text('changed\n', encoding='utf-8')
        with self.assertRaisesRegex(ValueError, 'clean checkout'):
            verify_tag(self.root, 'v1.0.0', '1.0.0')
        git(self.root, 'add', 'content.txt')
        with self.assertRaisesRegex(ValueError, 'clean checkout'):
            verify_tag(self.root, 'v1.0.0', '1.0.0')
        git(self.root, 'restore', '--staged', '--worktree', 'content.txt')
        (self.root / 'untracked.txt').touch()
        with self.assertRaisesRegex(ValueError, 'clean checkout'):
            verify_tag(self.root, 'v1.0.0', '1.0.0')

    def test_multiple_version_tags_on_one_commit_are_rejected(self) -> None:
        """Prevent later tags from changing version inference for an old release."""
        git(self.root, 'tag', 'v1.0.1')
        with self.assertRaisesRegex(ValueError, 'single version tag'):
            verify_tag(self.root, 'v1.0.0', '1.0.0')

    def test_shallow_history_is_rejected(self) -> None:
        """Require full history so version inference cannot silently change."""
        shallow = Path(self.directory.name) / 'shallow'
        subprocess.run(
            ['git', 'clone', '--quiet', '--depth', '1', self.root.as_uri(), str(shallow)],
            check=True,
        )
        with self.assertRaisesRegex(ValueError, 'full Git history'):
            verify_tag(shallow, 'v1.0.0', '1.0.0')


class ReleaseArtifactChecks(unittest.TestCase):
    def test_archive_checks_allow_branch_builds_and_retain_tag_provenance(self) -> None:
        """Inspect untagged CI archives without resolving a nonexistent release tag."""
        with TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'pyproject.toml').write_text(
                '[project]\nname = "theme"\nrequires-python = ">=3.11"\n'
                'license = "MIT"\nlicense-files = ["LICENSE", "NOTICE", "LICENSES/*.txt"]\n'
                'dependencies = []\nauthors = [{name = "Maintainer"}]\n'
                '[project.urls]\nSource = "https://example.invalid/theme"\n',
                encoding='utf-8',
            )
            (root / 'README.md').write_text('', encoding='utf-8')
            licences = {
                'LICENSE': b'Licence',
                'NOTICE': b'Notice',
                'LICENSES/zensical-ui.MIT.txt': b'Upstream licence',
            }
            theme = root / 'src/zensical_tarn'
            theme.mkdir(parents=True)
            # Complete standalone inputs, independent of the metadata fixture below.
            for name in (
                'design/tokens.json',
                'design/README.md',
                'docs/about/index.md',
                'docs/contributing/index.md',
                'CHANGELOG.md',
                'release-review.toml',
                'zensical.toml',
                'pyrightconfig.json',
                'scripts/README.md',
                'scripts/build_css.py',
                'tests/test_checks.py',
            ):
                target = root / name
                target.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(ROOT / name, target)
            assets: dict[str, bytes] = {}
            for name, target in (
                ('LICENSE', 'LICENSE.txt'),
                ('NOTICE', 'NOTICE.txt'),
                ('LICENSES/zensical-ui.MIT.txt', 'zensical-ui.MIT.txt'),
            ):
                path = root / name
                path.parent.mkdir(exist_ok=True)
                path.write_bytes(licences[name])
                assets[f'zensical_tarn/assets/licenses/tarn/{target}'] = licences[name]
            metadata = (
                b'Metadata-Version: 2.4\nName: theme\nVersion: 1.0.0\n'
                b'Requires-Python: >=3.11\nLicense-Expression: MIT\n'
                b'Description-Content-Type: text/markdown\nAuthor: Maintainer\n'
                b'Project-URL: Source, https://example.invalid/theme\n\n'
            )
            info = 'theme-1.0.0.dist-info'
            with zipfile.ZipFile(root / 'theme.whl', 'w') as wheel:
                for name, data in assets.items():
                    wheel.writestr(name, data)
                wheel.writestr(f'{info}/METADATA', metadata)
                for name, data in licences.items():
                    wheel.writestr(f'{info}/licenses/{name}', data)
                wheel.writestr(
                    f'{info}/entry_points.txt',
                    '[mkdocs.themes]\ntarn = zensical_tarn\n',
                )
            with tarfile.open(root / 'theme.tar.gz', 'w:gz') as source:
                for name, data in {
                    **{
                        path.relative_to(root).as_posix(): path.read_bytes()
                        for path in root.rglob('*')
                        if path.is_file() and path.suffix not in {'.whl', '.gz'}
                    },
                    'PKG-INFO': metadata,
                    **licences,
                    **{f'src/{name}': data for name, data in assets.items()},
                }.items():
                    member = tarfile.TarInfo(f'theme-1.0.0/{name}')
                    member.size = len(data)
                    source.addfile(member, io.BytesIO(data))
            for tag in (None, 'v1.0.0'):
                provenance = {'tag_object': 'verified-tag-object'}
                with (
                    self.subTest(tag=tag),
                    patch('check_release.source_version', return_value='1.0.0'),
                    patch('check_release.verify_tag', return_value=provenance) as verify,
                    patch('check_release.git', side_effect=AssertionError('Unexpected Git query')),
                ):
                    result = inspect_archives(root, root, tag)
                    self.assertEqual(result['git'], provenance if tag else None)
                    self.assertEqual(
                        result['tag_object'],
                        provenance['tag_object'] if tag else None,
                    )
                    if tag:
                        verify.assert_called_once_with(root, tag, '1.0.0')
                    else:
                        verify.assert_not_called()

    def test_release_check_requires_an_explicit_tag(self) -> None:
        """Keep the Hatch release check from approving untagged archives."""
        result = subprocess.run(
            [sys.executable, str(ROOT / 'scripts/check_release.py'), '--require-tag'],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('--require-tag requires --tag', result.stderr)


if __name__ == '__main__':
    unittest.main()
