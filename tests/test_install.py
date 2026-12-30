#!/usr/bin/env python3
"""Isolated installer behavior and package navigation checks."""
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

REPO = Path(__file__).resolve().parent.parent

class InstallerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.base = Path(self.temp.name).resolve()
        self.repo = self.base / 'repository'
        shutil.copytree(REPO, self.repo, ignore=shutil.ignore_patterns('.git', '.fudge-build', '.fudge-evals', '__pycache__'))
        self.home = self.base / 'home'
        self.home.mkdir()
        self.skills = self.home / '.codex/skills'
        self.env = dict(os.environ, HOME=str(self.home))
    def tearDown(self):
        self.temp.cleanup()
    def run_install(self, *args, success=True):
        result = subprocess.run(['bash', str(self.repo / 'install.sh'), *args], env=self.env, text=True, capture_output=True)
        self.assertEqual(result.returncode == 0, success, result.stdout + result.stderr)
        return result

    def test_public_names_select_documented_packages(self):
        roots = json.loads((self.repo / 'scripts/skill-manifest.json').read_text())['roots']
        readme = (self.repo / 'README.md').read_text()
        selections = []
        packages = set()
        for root, spec in roots.items():
            skill = (self.repo / spec['source'] / 'SKILL.md').read_text()
            public = next(line.removeprefix('name: ') for line in skill.splitlines() if line.startswith('name: '))
            self.assertIn(f'| `{public}` |', readme)
            selections.extend(['--skill', public])
            packages.add(spec.get('package', 'fudge-' + root))
        self.run_install('-a', 'codex', *selections, '-y')
        self.assertEqual({p.name for p in self.skills.iterdir()}, packages)
        for package in ('fudge-ship-auto', 'fudge-retro'):
            policy = (self.skills / package / 'agents/openai.yaml').read_text()
            self.assertIn('allow_implicit_invocation: false', policy)
        self.run_install('remove', '-a', 'codex', '--root', 'fudge:design', '-y')
        self.assertEqual({p.name for p in self.skills.iterdir()}, packages - {'fudge-design'})

    def test_performance_spelling_and_duplicate_selectors(self):
        self.run_install('-a', 'codex', '--root', 'fudge:optimize-performance',
                         '--skill', 'optimize-performance', '--skill', 'fudge-optimise-performance', '-y')
        self.assertEqual([p.name for p in self.skills.iterdir()], ['fudge-optimise-performance'])
        self.run_install('remove', '-a', 'codex', '--skill', 'fudge-optimize-performance', '-y')
        self.assertEqual(list(self.skills.iterdir()), [])
        self.run_install('-a', 'codex', '--skill', 'fudge:fudge-design', '-y', success=False)

    def test_defaults_and_standalone_navigation(self):
        self.run_install('install', '-a', 'codex')
        expected = {'fudge-' + n for n in ['design', 'ship', 'ship-pr', 'ship-auto', 'review', 'setup-project',
                                           'investigate', 'bug-fix', 'optimise-performance', 'visual-parity', 'ticket', 'retro']}
        expected.update({'fudge-plan', 'merge-risk'})
        self.assertEqual({p.name for p in self.skills.iterdir()}, expected)
        self.assertEqual({p.name for p in (self.repo / '.fudge-build').iterdir()}, expected)
        spec = importlib.util.spec_from_file_location('builder', self.repo / 'scripts/build_root_skills.py')
        builder = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(builder)
        builder.validate_source(json.loads((self.repo / "scripts/skill-manifest.json").read_text()))
        for skill in self.skills.iterdir():
            builder.validate_package(skill)
            marker = json.loads((skill / '.fudge-package.json').read_text())
            self.assertFalse((skill / 'references/roots' / marker['root']).exists())
            self.assertEqual(len(list(skill.rglob('SKILL.md'))), 1)
            self.assertTrue((skill / 'shared/artifact_path.py').is_file())
            for asset in ('htmlplan.css', 'htmlplan.js', 'pack.mjs'):
                self.assertEqual((skill / 'shared/report-deck/runtime' / asset).read_bytes(),
                                 (self.repo / 'plan/runtime' / asset).read_bytes())
        self.run_install('remove', '-a', 'codex', '--all', '-y')
        self.run_install('-a', 'codex', '--root', 'setup-project', '-y')
        self.assertEqual([p.name for p in self.skills.iterdir()], ['fudge-setup-project'])

    def test_shared_artifact_design_is_reachable_from_every_copied_skill(self):
        manifest = json.loads((self.repo / 'scripts/skill-manifest.json').read_text())
        packages = {spec.get('package', 'fudge-' + root) for root, spec in manifest['roots'].items()}
        design = 'shared/artifact-design.md'
        report = 'shared/report-deck/guide.md'
        example = 'shared/report-deck/assets/example-report.src.html'
        shared = {address: (self.repo / address).read_bytes() for address in (design, report, example)}
        for asset in ('htmlplan.css', 'htmlplan.js', 'pack.mjs'):
            shared['shared/report-deck/runtime/' + asset] = (self.repo / 'plan/runtime' / asset).read_bytes()

        self.run_install('-a', 'codex', '--all', '--copy', '-y')
        self.assertEqual({p.name for p in self.skills.iterdir()}, packages)
        shutil.rmtree(self.repo)
        for name in sorted(packages):
            with self.subTest(skill=name):
                package = self.skills / name
                self.assertFalse(package.is_symlink())
                self.assertIn(design, (package / 'SKILL.md').read_text())
                self.assertIn(report, (package / design).read_text())
                self.assertIn('assets/example-report.src.html', (package / report).read_text())
                for address, expected in shared.items():
                    self.assertTrue((package / address).read_bytes() == expected, address)

    def test_merge_risk_standalone_install_update_remove(self):
        for copy in (False, True):
            with self.subTest(copy=copy):
                args = ['-a', 'codex', '--root', 'merge-risk', '-y']
                if copy:
                    args.append('--copy')
                self.run_install(*args)
                package = self.skills / 'merge-risk'
                self.assertEqual({p.name for p in self.skills.iterdir()}, {'merge-risk'})
                self.assertEqual(package.is_symlink(), not copy)
                self.assertEqual(json.loads((package / '.fudge-package.json').read_text())['root'], 'merge-risk')
                self.assertEqual((package / 'SKILL.md').read_bytes(), (self.repo / 'merge-risk/SKILL.md').read_bytes())
                source = self.repo / 'merge-risk/SKILL.md'
                source.write_text(source.read_text() + '\nUpdated assessment fixture.\n')
                self.run_install(*args)
                self.assertIn('Updated assessment fixture.', (package / 'SKILL.md').read_text())
                self.run_install('remove', '-a', 'codex', '--root', 'merge-risk', '-y')
                self.assertFalse(package.exists() or package.is_symlink())

    def test_specialists_install_alone_as_portable_copies(self):
        required = {
            'ship-pr': ['references/modules/shipping/guide.md',
                        'references/modules/shipping/references/pr-delivery.md',
                        'references/roots/merge-risk/guide.md'],
            'ship-auto': ['references/modules/shipping/guide.md',
                          'references/modules/shipping/references/pr-delivery.md',
                          'references/roots/merge-risk/guide.md'],
            'investigate': [],
            'retro': ['agents/openai.yaml',
                      'references/roots/review/guide.md',
                      'references/roots/investigate/guide.md',
                      'references/roots/setup-project/guide.md',
                      'references/roots/ship/guide.md'],
            'bug-fix': ['references/modules/engineering/guide.md',
                        'references/modules/verification/guide.md',
                        'references/modules/shipping/references/pr-delivery.md'],
            'optimise-performance': ['references/modules/engineering/references/performance.md',
                         'references/modules/verification/guide.md'],
            'design': ['references/component-build.md',
                       'references/modules/design-system/references/extract-taste.md',
                       'references/modules/design-system/guide.md',
                       'references/modules/design-qa/guide.md',
                       'references/modules/ui-mock/guide.md',
                       'references/modules/ui-prototype/guide.md',
                       'references/modules/ux-research/guide.md',
                       'references/modules/content-architecture/guide.md',
                       'references/modules/interaction-design/guide.md',
                       'references/modules/accessible-ui/guide.md',
                       'references/modules/experience-measurement/guide.md',
                       'references/modules/design-experiment/guide.md',
                       'references/modules/engineering/references/performance.md',
                       'references/modules/verification/guide.md'],
            'visual-parity': ['references/modules/design-qa/guide.md',
                             'references/modules/verification/guide.md'],
        }
        spec = importlib.util.spec_from_file_location('builder', self.repo / 'scripts/build_root_skills.py')
        builder = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(builder)
        for root, resources in required.items():
            with self.subTest(root=root):
                self.run_install('-a', 'codex', '--root', root, '--copy', '-y')
                package = self.skills / ('fudge-' + root)
                self.assertFalse(package.is_symlink())
                self.assertEqual([p.name for p in self.skills.iterdir()], [package.name])
                for address in resources:
                    self.assertTrue((package / address).is_file(), address)
                if root == 'retro':
                    self.assertEqual((package / 'agents/openai.yaml').read_bytes(),
                                     (self.repo / 'fudge-retro/agents/openai.yaml').read_bytes())
                # Move the install away from its source/build: concrete links must
                # still resolve, including routes rewritten to the primary root.
                portable = self.base / ('portable-' + root)
                shutil.copytree(package, portable)
                builder.validate_package(portable)
                marker = json.loads((portable / '.fudge-package.json').read_text())
                self.assertEqual(marker['root'], root)
                self.assertFalse((portable / 'references/roots' / root).exists())
                self.assertEqual(len(list(portable.rglob('SKILL.md'))), 1)
                self.run_install('remove', '-a', 'codex', '--root', root, '-y')
        self.run_install('-a', 'codex', '--all', '-y')
        self.assertTrue(all((self.skills / ('fudge-' + root)).is_dir() for root in required))

    def test_removed_write_rejected_without_mutation(self):
        self.skills.mkdir(parents=True)
        old = self.skills / 'fudge-write'
        old.symlink_to(self.repo / 'fudge-write')
        for flag in ('--root', '--skill'):
            result = self.run_install('-a', 'codex', flag, 'fudge-write', '-y', success=False)
            self.assertIn('write has been removed', result.stderr)
            self.assertTrue(old.is_symlink())

    def test_write_retirement_all_hosts_and_package_closure(self):
        targets = ['.codex/skills', '.claude/skills', '.cursor/skills', '.config/opencode/skills']
        for target, mode in zip(targets, ['source', 'build', 'copy', 'foreign']):
            old = self.home / target / 'fudge-write'
            old.parent.mkdir(parents=True)
            if mode in ('source', 'build'):
                old.symlink_to(self.repo / ('fudge-write' if mode == 'source' else '.fudge-build/fudge-write'))
            else:
                old.mkdir()
                (old / ('manual.txt' if mode == 'foreign' else '.fudge-installer')).write_text('keep' if mode == 'foreign' else str(self.repo))
        self.run_install('-a', 'codex', '--root', 'setup-project', '-y')
        self.assertTrue((self.home / targets[0] / 'fudge-write').is_symlink())
        result = self.run_install('-a', 'codex', '-a', 'claude', '-a', 'cursor', '-a', 'opencode', '--all', '-y')
        manifest = json.loads((self.repo / 'scripts/skill-manifest.json').read_text())
        for index, target in enumerate(targets):
            directory = self.home / target
            old = directory / 'fudge-write'
            if index == 3:
                self.assertEqual((old / 'manual.txt').read_text(), 'keep')
            else:
                self.assertFalse(old.exists())
                self.assertFalse(old.is_symlink())
            for root, spec in manifest['roots'].items():
                package = directory / spec.get('package', 'fudge-' + root)
                metadata = json.loads((package / '.fudge-package.json').read_text())
                self.assertEqual(metadata['root'], root)
                for module in metadata['modules']:
                    self.assertTrue((package / 'references/modules' / module / 'guide.md').is_file())
            self.assertTrue((directory / 'fudge-ship/references/roots/setup-project/references/project-verification.md').is_file())
            self.assertTrue((directory / 'fudge-ship/references/modules/engineering/references/refactoring.md').is_file())
            self.assertTrue((directory / 'fudge-review/shared/test-effectiveness.md').is_file())
        self.assertIn('Installed 14 public skills for 4 agents', result.stdout)
        # Noninteractive default selection has the same retirement behavior.
        old = self.home / targets[0] / 'fudge-write'
        old.symlink_to(self.repo / 'fudge-write')
        self.run_install('-a', 'codex', '-y')
        self.assertFalse(old.exists() or old.is_symlink())

    def test_write_remove_all_owned_and_preserve_foreign(self):
        self.skills.mkdir(parents=True)
        old = self.skills / 'fudge-write'
        for mode in ('source', 'build', 'copy', 'foreign-link', 'foreign-copy'):
            if mode in ('source', 'build', 'foreign-link'):
                destination = self.base / 'foreign' if mode == 'foreign-link' else self.repo / ('fudge-write' if mode == 'source' else '.fudge-build/fudge-write')
                old.symlink_to(destination)
            else:
                old.mkdir()
                (old / '.fudge-installer').write_text(str(self.repo) if mode == 'copy' else str(self.base / 'elsewhere'))
            self.run_install('remove', '-a', 'codex', '--all', '-y')
            if mode.startswith('foreign'):
                self.assertTrue(old.exists() or old.is_symlink())
                if old.is_symlink():
                    old.unlink()
                else:
                    shutil.rmtree(old)
            else:
                self.assertFalse(old.exists() or old.is_symlink())

    def test_build_retires_only_marked_write_and_preserves_assets(self):
        output = self.base / 'build'
        output.mkdir()
        retired = output / 'fudge-write'
        retired.mkdir()
        (retired / '.fudge-build-generated').touch()
        unrelated = output / 'user-asset'
        unrelated.write_text('keep')
        def build():
            result = subprocess.run(['bash', str(self.repo / 'scripts/build-root-skills.sh'), str(output)], text=True, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        build()
        self.assertFalse(retired.exists())
        self.assertEqual(unrelated.read_text(), 'keep')
        retired.mkdir()
        (retired / 'manual.txt').write_text('keep')
        build()
        self.assertEqual((retired / 'manual.txt').read_text(), 'keep')
        shutil.rmtree(retired)
        foreign = self.base / 'foreign-build'
        foreign.mkdir()
        (foreign / '.fudge-build-generated').touch()
        retired.symlink_to(foreign)
        build()
        self.assertTrue(retired.is_symlink())
        self.assertTrue((foreign / '.fudge-build-generated').exists())

    def test_shared_report_runtime_is_portable_without_plan_dependency(self):
        self.run_install('-a', 'codex', '--root', 'setup-project', '--copy', '-y')
        package = self.skills / 'fudge-setup-project'
        metadata = json.loads((package / '.fudge-package.json').read_text())
        self.assertNotIn('plan', metadata['roots'])
        runtime = package / 'shared/report-deck/runtime'
        for name in ('htmlplan.css', 'htmlplan.js', 'pack.mjs'):
            self.assertEqual((runtime / name).read_bytes(),
                             (self.repo / 'plan/runtime' / name).read_bytes())
        source = package / 'shared/report-deck/assets/example-report.src.html'
        shutil.rmtree(self.repo)
        if not shutil.which('node'):
            self.skipTest('Node.js is required to exercise the HTML packer')
        packed = self.base / 'offline-report.html'
        result = subprocess.run(['node', str(runtime / 'pack.mjs'), str(source),
                                 '-o', str(packed)], cwd=self.base,
                                text=True, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        text = packed.read_text()
        self.assertIn('<style data-htmlplan>', text)
        self.assertIn('<script data-htmlplan>', text)
        self.assertNotIn('href="../../../plan/runtime/', text)
        self.assertNotIn('src="../../../plan/runtime/', text)
        self.assertIn('<header data-document-kind="Report">', text)
        main = text.partition('\n<main>')[2].partition('\n</main>')[0]
        for section in ('delivery', 'retry-fix', 'coverage'):
            self.assertRegex(main, rf'<section id="{section}">\s*<h2>')
        self.assertNotRegex(main, r'<(?:doc-plan|doc-claim|details)\b|<doc-code\b[^>]*\bcollapsed\b')

    def test_ship_plan_packs_without_source_checkout(self):
        self.run_install('-a', 'codex', '--root', 'ship', '--copy', '-y')
        installed = self.skills / 'fudge-ship'
        self.assertEqual({p.name for p in self.skills.iterdir()}, {'fudge-ship'})
        marker = json.loads((installed / '.fudge-package.json').read_text())
        self.assertIn('plan', marker['modules'])
        module = installed / 'references/modules/plan'
        self.assertTrue((module / 'guide.md').is_file())
        self.assertFalse((module / 'SKILL.md').exists())
        for source in (self.repo / 'plan').rglob('*'):
            if source.is_file() and source.name != 'SKILL.md':
                self.assertEqual((module / source.relative_to(self.repo / 'plan')).read_bytes(), source.read_bytes())
        # A copied installation must work after the entire checkout disappears.
        shutil.rmtree(self.repo)
        if not shutil.which('node'):
            self.skipTest('Node.js is required to exercise the HTML packer')
        packed = self.base / 'standalone-plan.html'
        result = subprocess.run([
            'node', str(module / 'runtime/pack.mjs'),
            str(module / 'examples/sample-plan.html'),
            '--root', str(module), '-o', str(packed),
        ], cwd=self.base, text=True, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        text = packed.read_text()
        self.assertIn('<style data-htmlplan>', text)
        self.assertIn('<script data-htmlplan>', text)
        self.assertNotIn('src="../runtime/htmlplan.js"', text)
        self.assertNotIn('href="../runtime/htmlplan.css"', text)

    def test_plan_standalone_update_remove_and_coexistence(self):
        for copy in (False, True):
            with self.subTest(copy=copy):
                args = ['-a', 'codex', '--skill', 'plan', '-y']
                if copy:
                    args.append('--copy')
                self.run_install(*args)
                installed = self.skills / 'fudge-plan'
                self.assertEqual({p.name for p in self.skills.iterdir()}, {'fudge-plan'})
                self.assertEqual(installed.is_symlink(), not copy)
                self.assertEqual(json.loads((installed / '.fudge-package.json').read_text())['root'], 'plan')
                for source in (self.repo / 'plan').rglob('*'):
                    if source.is_file():
                        self.assertEqual((installed / source.relative_to(self.repo / 'plan')).read_bytes(), source.read_bytes())
                source = self.repo / 'plan/SKILL.md'
                source.write_text(source.read_text() + '\nStandalone HTML update fixture.\n')
                self.run_install(*args)
                self.assertIn('Standalone HTML update fixture.', (installed / 'SKILL.md').read_text())
                self.run_install('-a', 'codex', '--root', 'ship', '-y')
                self.assertTrue((installed / 'SKILL.md').exists())
                self.assertTrue((self.skills / 'fudge-ship/references/modules/plan/guide.md').exists())
                listing = self.run_install('list', '-a', 'codex')
                self.assertIn('owned  fudge-plan', listing.stdout)
                self.run_install('remove', '-a', 'codex', '--root', 'plan', '-y')
                self.assertFalse(installed.exists())
                self.assertFalse(installed.is_symlink())
                self.assertTrue((self.skills / 'fudge-ship').exists())
                self.run_install('remove', '-a', 'codex', '--all', '-y')

    def test_plan_copy_packs_without_checkout(self):
        self.run_install('-a', 'codex', '--root', 'plan', '--copy', '-y')
        installed = self.skills / 'fudge-plan'
        shutil.rmtree(self.repo)
        if not shutil.which('node'):
            self.skipTest('Node.js is required to exercise the HTML packer')
        packed = self.base / 'standalone-plan.html'
        result = subprocess.run(['node', str(installed / 'runtime/pack.mjs'),
            str(installed / 'examples/sample-plan.html'), '--root', str(installed), '-o', str(packed)],
            cwd=self.base, text=True, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn('<script data-htmlplan>', packed.read_text())
        self.assertIn('<style data-htmlplan>', packed.read_text())

    def test_plan_foreign_and_legacy_ownership(self):
        self.skills.mkdir(parents=True)
        legacy = self.skills / 'html-plan'
        legacy.symlink_to(self.repo / 'html-plan')
        old_package = self.skills / 'fudge-html-plan'
        old_package.symlink_to(self.repo / '.fudge-build/fudge-html-plan')
        self.run_install('-a', 'codex', '--root', 'ship', '-y')
        self.assertTrue(legacy.is_symlink())
        self.assertTrue(old_package.is_symlink())
        foreign = self.skills / 'fudge-plan'
        foreign.symlink_to(self.base / 'missing')
        self.run_install('-a', 'codex', '--root', 'html-plan', '-y', success=False)
        self.assertTrue(foreign.is_symlink())
        self.assertTrue(legacy.is_symlink())
        self.assertTrue(old_package.is_symlink())
        foreign.unlink()
        self.run_install('-a', 'codex', '--root', 'html-plan', '-y')
        self.assertFalse(legacy.is_symlink())
        self.assertFalse(old_package.is_symlink())
        self.assertTrue(foreign.is_symlink())
        legacy.symlink_to(self.base / 'unrelated')
        old_package.mkdir()
        (old_package / 'manual.txt').write_text('keep')
        self.run_install('-a', 'codex', '--all', '-y')
        self.run_install('remove', '-a', 'codex', '--all', '-y')
        self.assertTrue(legacy.is_symlink())
        self.assertEqual((old_package / 'manual.txt').read_text(), 'keep')
        self.assertFalse(foreign.is_symlink())

    def test_plan_legacy_copy_and_selection_aliases(self):
        self.skills.mkdir(parents=True)
        for name in ('html-plan', 'fudge-html-plan'):
            with self.subTest(name=name):
                legacy = self.skills / name
                legacy.mkdir()
                (legacy / '.fudge-installer').write_text(str(self.repo) + '\n')
                self.run_install('-a', 'codex', '--skill', name, '--copy', '-y')
                self.assertFalse(legacy.exists())
                self.assertTrue((self.skills / 'fudge-plan/SKILL.md').is_file())
                self.run_install('remove', '-a', 'codex', '--root', name, '-y')
                self.assertFalse((self.skills / 'fudge-plan').exists())
                legacy.mkdir()
                (legacy / '.fudge-installer').write_text(str(self.repo) + '\n')
                self.run_install('remove', '-a', 'codex', '--root', 'plan', '-y')
                self.assertFalse(legacy.exists())

    def test_copy_update(self):
        self.run_install('-a', 'codex', '--root', 'setup-project', '--copy', '-y')
        installed = self.skills / 'fudge-setup-project'
        self.assertFalse(installed.is_symlink())
        (self.repo / 'fudge-setup-project/SKILL.md').write_text((self.repo / 'fudge-setup-project/SKILL.md').read_text() + '\nUpdate fixture.\n')
        self.run_install('-a', 'codex', '--root', 'setup-project', '--copy', '-y')
        self.assertIn('Update fixture.', (installed / 'SKILL.md').read_text())
    def test_migration_preserves_foreign_entries(self):
        self.skills.mkdir(parents=True)
        (self.skills / 'fudge-conventions').symlink_to(self.repo / 'fudge-conventions')
        old = self.skills / 'fudge-mindmap'
        old.mkdir()
        (old / '.fudge-installer').write_text(str(self.repo) + '\n')
        foreign = self.skills / 'fudge-ui-mock'
        foreign.mkdir()
        (foreign / 'manual.txt').write_text('keep')
        legacy_design = self.skills / 'fudge-design-system'
        legacy_design.symlink_to(self.repo / 'fudge-design-system')
        dangling = self.skills / 'fudge-delegate'
        dangling.symlink_to(self.base / 'unrelated-missing')
        self.run_install('-a', 'codex', '--root', 'conventions', '-y')
        self.assertFalse((self.skills / 'fudge-conventions').is_symlink())
        self.assertFalse(old.exists())
        self.assertEqual((foreign / 'manual.txt').read_text(), 'keep')
        self.assertTrue(dangling.is_symlink())
        self.assertTrue(legacy_design.is_symlink())
        result = self.run_install('-a', 'codex', '--root', 'design')
        self.assertIn(str(legacy_design), result.stdout)
        self.assertFalse(legacy_design.is_symlink())
        self.run_install('remove', '-a', 'codex', '--all', '-y')
        self.assertTrue(foreign.exists())
        self.assertTrue(dangling.is_symlink())
    def test_renamed_roots_migrate_owned_entries_and_preserve_foreign_entries(self):
        self.skills.mkdir(parents=True)
        legacy_link = self.skills / 'fudge-setup'
        legacy_link.symlink_to(self.repo / '.fudge-build/fudge-setup')
        legacy_copy = self.skills / 'fudge-hillclimb'
        legacy_copy.mkdir()
        (legacy_copy / '.fudge-installer').write_text(str(self.repo) + '\n')
        foreign = self.skills / 'fudge-investigation'
        foreign.mkdir()
        (foreign / 'SKILL.md').write_text('Manual skill\n')

        self.run_install('-a', 'codex', '--root', 'setup', '--skill', 'fudge-hillclimb',
                         '--root', 'investigation', '-y')

        self.assertFalse(legacy_link.is_symlink())
        self.assertFalse(legacy_copy.exists())
        self.assertEqual((foreign / 'SKILL.md').read_text(), 'Manual skill\n')
        for name in ('setup-project', 'optimise-performance', 'investigate'):
            skill = self.skills / f'fudge-{name}' / 'SKILL.md'
            self.assertIn(f'\nname: fudge:{name}\n', skill.read_text())

    def test_cleanup_is_scoped_to_selected_owner(self):
        self.skills.mkdir(parents=True)
        legacy = self.skills / 'fudge-ui-mock'
        legacy.symlink_to(self.repo / 'fudge-ui-mock')
        result = self.run_install('-a', 'codex', '--root', 'setup-project')
        self.assertTrue(legacy.is_symlink())
        self.assertNotIn(str(legacy), result.stdout)
        result = self.run_install('-a', 'codex', '--root', 'design')
        self.assertFalse(legacy.is_symlink())
        self.assertIn('Retired entries to remove:', result.stdout)
        self.assertIn(str(legacy), result.stdout)
    def test_nonterminal_remove_requires_yes(self):
        self.run_install('-a', 'codex', '--root', 'setup-project')
        self.run_install('remove', '-a', 'codex', '--all', success=False)
        self.assertTrue((self.skills / 'fudge-setup-project').is_symlink())
    def test_foreign_selected_root_is_protected(self):
        self.skills.mkdir(parents=True)
        foreign = self.skills / 'fudge-setup-project'
        foreign.symlink_to(self.base / 'missing')
        self.run_install('-a', 'codex', '--root', 'setup-project', '-y', success=False)
        self.assertTrue(foreign.is_symlink())
    def test_legacy_selection_and_removed_skill(self):
        self.run_install('-a', 'codex', '--no-roots', '--skill', 'ui-mock', '-y')
        self.assertEqual([p.name for p in self.skills.iterdir()], ['fudge-design'])
        result = self.run_install('-a', 'codex', '--skill', 'mindmap', '-y', success=False)
        self.assertIn('removed', result.stderr)

    def test_design_migrates_owned_ux_and_prototype_for_selected_hosts(self):
        self.skills.mkdir(parents=True)
        ux = self.skills / 'fudge-ux'
        ux.symlink_to(self.repo / 'fudge-ux')
        prototype = self.skills / 'fudge-prototype'
        prototype.mkdir()
        (prototype / '.fudge-installer').write_text(str(self.repo) + '\n')

        claude = self.home / '.claude/skills'
        claude.mkdir(parents=True)
        former_package = self.repo / '.fudge-build/fudge-prototype'
        former_package.mkdir(parents=True)
        (former_package / '.fudge-build-generated').touch()
        (former_package / 'SKILL.md').write_text('working legacy package\n')
        other_host = claude / 'fudge-prototype'
        other_host.symlink_to(former_package)
        foreign = claude / 'fudge-ux'
        foreign.mkdir()
        (foreign / 'SKILL.md').write_text('manually installed\n')

        self.run_install('-a', 'codex', '--root', 'setup-project', '-y')
        self.assertTrue(ux.is_symlink())
        self.assertTrue(prototype.is_dir())
        self.assertTrue((other_host / 'SKILL.md').is_file())

        result = self.run_install('-a', 'codex', '--root', 'ux', '--skill', 'fudge-prototype', '--copy', '-y')
        self.assertIn('Migration: ux → fudge:design', result.stdout)
        self.assertIn('Migration: prototype → fudge:design', result.stdout)
        self.assertIn('Installed 1 public skills for 1 agents', result.stdout)
        self.assertFalse(ux.exists() or ux.is_symlink())
        self.assertFalse(prototype.exists())
        self.assertTrue((self.skills / 'fudge-design/SKILL.md').is_file())
        self.assertTrue((other_host / 'SKILL.md').is_file())

        self.run_install('-a', 'claude', '--root', 'design', '-y')
        self.assertFalse(other_host.exists() or other_host.is_symlink())
        self.assertTrue((claude / 'fudge-design/SKILL.md').is_file())
        self.assertEqual((foreign / 'SKILL.md').read_text(), 'manually installed\n')

    def test_legacy_design_removal_targets_only_the_requested_package(self):
        self.skills.mkdir(parents=True)
        packages = {'fudge-design', 'fudge-ux', 'fudge-prototype'}
        selections = (('--root', 'ux'), ('--skill', 'fudge-ux'),
                      ('--root', 'fudge-prototype'), ('--skill', 'prototype'))
        for flag, selection in (*selections, ('--root', 'design')):
            with self.subTest(flag=flag, selection=selection):
                for name in packages:
                    entry = self.skills / name
                    entry.mkdir(exist_ok=True)
                    (entry / '.fudge-installer').write_text(str(self.repo) + '\n')
                self.run_install('remove', '-a', 'codex', flag, selection, '-y')
                selected = 'fudge-' + selection.removeprefix('fudge-')
                remaining = set() if selection == 'design' else packages - {selected}
                self.assertEqual({entry.name for entry in self.skills.iterdir()}, remaining)

    def test_system_decomposition_migrates_into_ship(self):
        self.skills.mkdir(parents=True)
        legacy = self.skills / 'fudge-system-decomposition'
        legacy.symlink_to(self.repo / 'fudge-system-decomposition')
        self.run_install('-a', 'codex', '--root', 'setup-project', '-y')
        self.assertTrue(legacy.is_symlink())
        self.run_install('-a', 'codex', '--skill', 'system-decomposition', '-y')
        self.assertFalse(legacy.is_symlink())
        module = self.skills / 'fudge-ship/references/modules/system-decomposition'
        self.assertTrue((module / 'guide.md').is_file())
        self.assertTrue((module / 'references/lenses.md').is_file())
        self.assertFalse((module / 'SKILL.md').exists())
    def test_bad_navigation_and_unmarked_build_are_rejected(self):
        source = self.repo / 'fudge-setup-project/SKILL.md'
        source.write_text(source.read_text() + '\nRead `references/modules/missing/guide.md`.\n')
        self.run_install('-a', 'codex', '--root', 'setup-project', '-y', success=False)
        self.assertFalse(self.skills.exists())
        source.write_text(source.read_text().replace('\nRead `references/modules/missing/guide.md`.\n', ''))
        package = self.repo / '.fudge-build/fudge-setup-project'
        package.mkdir(parents=True)
        (package / 'manual.txt').write_text('keep')
        self.run_install('-a', 'codex', '--root', 'setup-project', '-y', success=False)
        self.assertEqual((package / 'manual.txt').read_text(), 'keep')

if __name__ == '__main__':
    unittest.main()
