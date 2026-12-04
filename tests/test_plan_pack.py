"""Exercise plan guidance warnings through the public packer CLI."""
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

PACK = Path(__file__).resolve().parents[1] / 'plan/runtime/pack.mjs'


@unittest.skipUnless(shutil.which('node'), 'Node.js is required')
class PlanPackTests(unittest.TestCase):
    def lint(self, prose='', decisions=0, title='Scheduling Messages in PostBox', size='', why=False, exhibit='', review=False):
        context = '<p class="why">Today the user retries by hand.</p>' if why else ''
        asks = ''.join(f'<doc-ask id="q{i}"><p>Keep this choice?</p>{context}<label><input type="radio" name="q{i}" value="yes" checked>Yes</label></doc-ask>' for i in range(decisions))
        plan = f'<doc-plan size="{size}">' if size else '<doc-plan>'
        thread = '' if review else '<details class="thread"><summary>Why · 1 request</summary></details>'
        exhibit = exhibit or '<doc-mock frame="none" w="440"><template>Schedule</template></doc-mock>'
        page = f'<!doctype html><html><meta charset="utf-8"><link rel="stylesheet" href="htmlplan.css"><script src="htmlplan.js" defer></script><title>Message Plan</title><body><header><h1>{title}</h1>{thread}</header><main>{plan}<doc-claim><p>{prose or "Users can schedule messages."}</p>{exhibit}{asks}</doc-claim><doc-claim aux="scope"><p>Normal sending stays unchanged.</p><ul><li>Normal send</li></ul></doc-claim></doc-plan></main></body></html>'
        result = self.lint_page(page)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        return result.stdout + result.stderr

    def lint_page(self, page):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / 'plan.html'
            source.write_text(page)
            return subprocess.run(['node', str(PACK), str(source), '--lint-only'], capture_output=True, text=True)

    def sectioned(self, main, kind='Implementation plan', sizing=' data-plan-size="small"'):
        return (f'<!doctype html><html><meta charset="utf-8"><link rel="stylesheet" href="htmlplan.css">'
                f'<script src="htmlplan.js" defer></script><title>Scheduled Sends in PostBox</title>'
                f'<body><header data-document-kind="{kind}"><h1>Schedule Sends in PostBox</h1></header>'
                f'<main{sizing}>{main}</main></body></html>')

    def test_open_plan_excludes_builder_from_its_decision_budget(self):
        builder_text = ' '.join(['Validate the scheduled send result.'] * 180)
        reading = '<section id="changes"><h2>What changes</h2><p>Users can schedule outgoing mail.</p></section>'
        builder = f'<section id="builder" data-reading="build"><h2>For the builder</h2><p>{builder_text}</p></section>'
        result = self.lint_page(self.sectioned(reading + builder))
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertIn('size="small" budget ~2 min', output)
        self.assertNotIn('over the ~2 min budget', output)
        slow = self.lint_page(self.sectioned(builder.replace(' id="builder" data-reading="build"', ' id="changes"')))
        self.assertIn('over the ~2 min budget', slow.stdout + slow.stderr)

    def test_open_documents_reject_fold_controls_but_allow_inert_examples(self):
        examples = ('<doc-mock frame="none" w="440"><template>'
                    '<details><summary>Product disclosure</summary>Product detail</details>'
                    '</template></doc-mock><doc-code><script type="text/plain">'
                    '<details>Sample markup</details></script></doc-code>')
        base = '<section id="changes"><h2>What changes</h2>{}</section>'
        result = self.lint_page(self.sectioned(base.format(examples), kind='Code review', sizing=''))
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        for fold in ('<details open><summary>Builder detail</summary>Text</details>',
                     '<doc-code collapsed>folded example</doc-code>'):
            with self.subTest(fold=fold):
                report = self.lint_page(self.sectioned(base.format(fold), kind='Code review', sizing=''))
                self.assertNotEqual(report.returncode, 0, report.stdout + report.stderr)
                self.assertIn('open documents cannot fold content', report.stdout + report.stderr)

    def test_decision_warning_starts_at_six(self):
        for count in (0, 1, 5):
            with self.subTest(count=count):
                self.assertNotIn('decisions —', self.lint(decisions=count))
        self.assertIn('6 decisions —', self.lint(decisions=6))

    def test_uncertainty_and_recommendation_are_not_rewritten(self):
        output = self.lint('The user might retry. The app should retain input. It may fail.')
        self.assertNotIn('ASD-STE100', output)
        self.assertNotIn('"might" → "can"', output)
        self.assertNotIn('"should" → "must"', output)

    def test_title_budget_matches_guidance(self):
        for title in ('Messages', 'Scheduling All Delayed Messages in the PostBox Client'):
            with self.subTest(title=title):
                self.assertIn('3 to 7 words', self.lint(title=title))

    def test_plain_language_advice_remains_available_for_prose(self):
        self.assertIn('Plain language: consider "utilize"', self.lint('Users utilize the calendar.'))

    def test_quoted_and_code_text_do_not_trigger_plain_language_advice(self):
        output = self.lint('<doc-quote>We utilize the system.</doc-quote><code>utilize()</code>')
        self.assertNotIn('"utilize"', output)

    def test_plan_without_size_is_asked_for_one(self):
        self.assertIn('add size="small|bounded|architectural"', self.lint())
        self.assertNotIn('add size=', self.lint(size='bounded'))

    def test_decision_path_reports_read_time_against_the_budget(self):
        output = self.lint(size='small')
        self.assertIn('decision path ≈', output)
        self.assertIn('size="small" budget ~2 min', output)
        self.assertNotIn('over the ~2 min budget', output)
        long_prose = ' '.join(['Users can schedule messages for later.'] * 140)
        self.assertIn('over the ~2 min budget for size="small"', self.lint(prose=long_prose, size='small'))

    def test_review_and_report_trees_get_no_plan_rules(self):
        output = self.lint(decisions=1, review=True)
        self.assertNotIn('add size=', output)
        self.assertNotIn('no context', output)
        self.assertNotIn('decision path', output)

    def test_a_plan_decision_needs_context(self):
        self.assertIn('no context — add a second <p class="why">', self.lint(decisions=1, size='small'))
        self.assertNotIn('no context', self.lint(decisions=1, size='small', why=True))

    def test_case_table_needs_example_today_and_planned(self):
        bare = '<doc-cases><table><tr><th>Situation</th><th>Result</th></tr><tr><td>Past case</td><td>Saved</td></tr></table></doc-cases>'
        output = self.lint(size='small', exhibit=bare)
        for column in ('no Today column', 'no Planned column', 'no Example column'):
            with self.subTest(column=column):
                self.assertIn(column, output)
        full = '<doc-cases><table><tr><th>Situation</th><th>Example</th><th>Today</th><th>Planned</th></tr><tr><td>Past case</td><td>10 Jun</td><td>422</td><td>Saved</td></tr></table></doc-cases>'
        output = self.lint(size='small', exhibit=full)
        self.assertNotIn('column —', output)
        self.assertNotIn('unknown element', output)

if __name__ == '__main__':
    unittest.main()
