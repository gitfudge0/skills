"""Exercise suite generation against temporary packages without invoking a model."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


REPO = Path(__file__).resolve().parents[1]
GENERATOR = REPO / 'scripts/eval_cases.py'


class EvaluationSuites(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        work = Path(temp.name)
        self.output = work / 'suites'
        self.build = work / 'build'
        roots = json.loads((REPO / 'scripts/skill-manifest.json').read_text())['roots']
        self.roots = set(roots)
        self.packages = {spec.get('package', 'fudge-' + root) for root, spec in roots.items()}
        for package in self.packages:
            directory = self.build / package
            directory.mkdir(parents=True)
            (directory / 'SKILL.md').write_text(package)

    def generate(self, *filters):
        subprocess.run([sys.executable, GENERATOR, '--build', self.build, '--out', self.output,
                        *filters], check=True, capture_output=True)

    def test_every_owner_competes_against_all_roots(self):
        self.generate('--case', 'routing-*')
        wrapper = self.output / 'all-skills'
        skills = {p.parent.name for p in wrapper.glob('skills/*/SKILL.md')}
        self.assertEqual(skills, self.packages)
        cases = [json.loads(p.read_text()) for p in wrapper.glob('evals/*/case.yaml')]
        self.assertEqual({case['tags'][0] for case in cases}, self.roots)
        for case in cases:
            self.assertIn('selected-owner', {g['name'] for g in case['graders']})
        (wrapper / 'skills/merge-risk/SKILL.md').unlink()
        check = subprocess.run([sys.executable, GENERATOR, '--check', wrapper],
                               capture_output=True, text=True)
        self.assertNotEqual(check.returncode, 0)
        self.assertIn('merge-risk', check.stderr)

    def test_root_filter_keeps_isolated_cases_separate(self):
        self.generate('--root', 'review')
        isolated = self.output / 'fudge-review'
        self.assertEqual([p.name for p in (isolated / 'skills').iterdir()], ['fudge-review'])
        self.assertFalse(list(isolated.glob('evals/routing-*')))
        routing = self.output / 'all-skills'
        self.assertEqual({p.name for p in (routing / 'skills').iterdir()}, self.packages)
        owners = {json.loads(p.read_text())['tags'][0] for p in routing.glob('evals/*/case.yaml')}
        self.assertEqual(owners, {'review'})


if __name__ == '__main__':
    unittest.main()
