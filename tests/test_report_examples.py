"""Portable report examples retain contracts while sharing the plan runtime."""
import re
import subprocess
import shutil
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RUNTIME = ROOT / 'plan/runtime'
EXAMPLES = {
    'Implementation plan': ('plan/examples/sample-plan.html',
                            'plan/examples/sample-plan.packed.html'),
    'Code review': ('fudge-review/assets/example-review.src.html',
                    'fudge-review/assets/example-review.html'),
    'Test matrix &amp; results': ('modules/test-plan/assets/example.src.html',
                                 'modules/test-plan/assets/example.html'),
    'Decision brief': ('modules/decision-room/assets/example.src.html',
                       'modules/decision-room/assets/example.html'),
    'Report': ('shared/report-deck/assets/example-report.src.html',
               'shared/report-deck/assets/example-report.html'),
}


class ReportExamplesTests(unittest.TestCase):
    def test_examples_pack_canonical_runtime_without_external_assets(self):
        for kind, (source_path, checked_in) in EXAMPLES.items():
            with self.subTest(kind=kind), tempfile.TemporaryDirectory() as temp:
                source = ROOT / source_path
                text = source.read_text()
                self.assertRegex(text, rf'<header\b[^>]*data-document-kind="{re.escape(kind)}"')
                self.assertIn('class="document-meta"', text)
                if kind != 'Implementation plan':
                    self.assertNotIn('<doc-ask', text)
                self.assertNotRegex(text, r'<style\b(?![^>]*\bdata-mock-shared\b)')
                output = Path(temp) / 'report.html'
                subprocess.run(['node', str(RUNTIME / 'pack.mjs'), str(source), '-o', str(output)],
                               check=True, capture_output=True)
                self.assertEqual(output.read_bytes(), (ROOT / checked_in).read_bytes(),
                                 f'Regenerate {checked_in} with the shared packer')
                packed = output.read_text()
                self.assertIn((RUNTIME / 'htmlplan.css').read_text().strip(), packed)
                self.assertIn((RUNTIME / 'htmlplan.js').read_text().strip(), packed)
                self.assertNotRegex(packed, r'<(?:link|script)\b[^>]*(?:href|src)=')
                content = re.search(r'<main\b[^>]*>[\s\S]*?</main>', text)[0]
                self.assertRegex(content, r'<section\b[^>]*\bid="[^"]+"[^>]*>\s*<h2\b')
                self.assertNotRegex(content, r'<(?:doc-plan|doc-claim|details|summary)\b|\s(?:hidden|collapsed)(?=\s|=|>)')
                self.assertIn(content, packed)
                for tag in ('section', 'article', 'h3', 'h4'):
                    ids = rf'<{tag}\b[^>]*\bid="([^"]+)"'
                    self.assertEqual(re.findall(ids, text), re.findall(ids, packed))

    def test_installed_packer_resolves_assets_without_source_tree(self):
        for module in ('test-plan', 'decision-room'):
            with self.subTest(module=module), tempfile.TemporaryDirectory() as temp:
                package = Path(temp)
                runtime = package / 'shared/report-deck/runtime'
                runtime.mkdir(parents=True)
                for name in ('htmlplan.css', 'htmlplan.js', 'pack.mjs'):
                    shutil.copyfile(ROOT / 'plan/runtime' / name, runtime / name)
                source = package / 'references/modules' / module / 'assets/example.src.html'
                source.parent.mkdir(parents=True)
                shutil.copyfile(ROOT / 'modules' / module / 'assets/example.src.html', source)
                output = package / 'portable.html'
                subprocess.run(['node', str(runtime / 'pack.mjs'), str(source), '-o', str(output)], check=True, capture_output=True)
                self.assertIn((runtime / 'htmlplan.css').read_text().strip(), output.read_text())
                self.assertIn((runtime / 'htmlplan.js').read_text().strip(), output.read_text())

    def test_case_results_and_limits_survive_packing(self):
        source = ROOT / 'modules/test-plan/assets/example.src.html'
        packed = ROOT / 'modules/test-plan/assets/example.html'
        for path in (source, packed):
            text = path.read_text()
            cases = re.findall(r'<article id="((?:R|U|I|E)\d+)">(.*?)</article>', text, re.S)
            self.assertEqual({key for key, _ in cases}, {'R1', 'R2', 'R3', 'U1', 'U2', 'U3', 'U4', 'U5', 'U6', 'U7', 'I1', 'E1', 'E2', 'E3'})
            rows = dict(cases)
            self.assertIn('FAIL', rows['U2'])
            for case in ('E1', 'E2', 'E3'):
                self.assertIn('NOT RUN', rows[case])
                self.assertRegex(rows[case], r'NOT RUN — .+?</dd>')
            for _, content in cases:
                for field in ('Priority', 'Scenario', 'Expected', 'Execution', 'Evidence'):
                    self.assertIn(field, content)
            self.assertIn('id="gaps"', text)
            self.assertIn('id="out-of-scope"', text)
            self.assertIn('Fictional', text)
            coverage = re.findall(
                r'<tr><td><a href="#(regression|unit|integration|e2e)">[^<]+</a></td>'
                r'<td>(\d+)</td><td>(\d+)</td><td>(\d+)</td></tr>', text
            )
            self.assertEqual([row[0] for row in coverage], ['regression', 'unit', 'integration', 'e2e'])
            self.assertEqual([sum(int(row[i]) for row in coverage) for i in (1, 2, 3)],
                             [10, 1, 3])

    def test_review_findings_have_open_cause_evidence_and_locations(self):
        source = (ROOT / 'fudge-review/assets/example-review.src.html').read_text()
        findings = dict(re.findall(r'<article id="(R\d+)">(.*?)</article>', source, re.S))
        self.assertEqual(set(findings), {'R1', 'R2', 'R3', 'R4'})
        for finding_id, content in findings.items():
            self.assertIn(f'<h4 id="{finding_id}-cause">Cause</h4>', content)
            self.assertIn(f'<h4 id="{finding_id}-where">Where</h4>', content)
            self.assertIn('<script type="text/plain">', content)
        self.assertIn('SUSPECTED', findings['R3'])
        self.assertIn('pre-existing', findings['R4'])

    def test_decision_recommendation_precedes_simulation(self):
        for name in ('example.src.html', 'example.html'):
            text = (ROOT / 'modules/decision-room/assets' / name).read_text()
            self.assertLess(text.index('id="recommendation"'), text.index('id="perspectives"'))
            for key in ('risks', 'conditions', 'out-of-scope', 'evidence'):
                self.assertIn(f'id="{key}"', text)
            self.assertIn('simulated', text.lower())
            self.assertIn('assumption', text.lower())


if __name__ == '__main__':
    unittest.main()
