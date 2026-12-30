"""Verify the actual response sheet and local persistence in an isolated Chromium profile."""
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

RUNTIME = Path(__file__).resolve().parents[1] / 'plan/runtime/htmlplan.js'
CHROMIUM = shutil.which('chromium') or shutil.which('google-chrome')

PAGE = """<!doctype html><meta charset="utf-8"><title>Decision test</title>
<header data-document-kind="Implementation plan"><h1>Decision test</h1></header>
<main data-plan-size="small"><section id="scope"><h2>Choices</h2>
<doc-ask id="retry"><p>Retry?</p>
<label><input type="radio" name="mode" value="yes" checked>Retry now</label>
<label><input type="radio" name="mode" value="no">Wait</label>
<textarea name="mode.note"></textarea></doc-ask>
<doc-ask id="text"><p>When?</p><textarea name="when"></textarea></doc-ask>
</section></main>
<script>
if (!location.search) {
  // Legacy sessions persisted visibility and values, even for untouched defaults.
  localStorage.setItem('nw:' + location.pathname + ':' + document.title,
    JSON.stringify({seen: {retry: 1}, answers: {mode: 'yes'}}));
}
</script>
<script defer src="htmlplan.js"></script>
<script>
window.addEventListener('load', () => {
  const $ = selector => document.querySelector(selector);
  const check = (pass, why) => { if (!pass) throw Error(why); };
  const edit = (selector, value) => {
    $(selector).value = value;
    $(selector).dispatchEvent(new Event('input', {bubbles: true}));
  };
  const response = () => {
    $('.nw-respond').click();
    const text = $('.nw-resp pre').textContent;
    $('.nw-sheet-x').click();
    return text;
  };
  try {
    if (!location.search) {
      $('.nw-next').click();
      edit('[name="mode.note"]', 'Review carefully');
      const pending = response();
      check(pending.includes('viewed, unanswered') && pending.includes('Review carefully')
        && !pending.includes('Retry now'), 'viewing or writing a note confirmed the default');
      edit('[data-own-answer]', 'Retry tomorrow');
      check(response().includes('Retry tomorrow'), 'custom reply missing');
      edit('[data-own-answer]', ' ');
      check($('#retry.todo'), 'clearing the reply confirmed a default');
      $('#retry .confirm-answer').click();
      check(response().includes('confirmed as proposed'), 'default confirmation missing');
      $('[value="no"]').click();
      check(response().includes('**Wait**'), 'new option missing');
      $('[value="yes"]').click();
      edit('[name="when"]', '  ');
      check($('#text.todo'), 'empty free text counted');
      edit('[name="when"]', 'Tomorrow');
      check($('.nw-next').hidden, 'explicit answers pending');
      setTimeout(() => { location.search = '?reload'; }, 500);
    } else {
      const restored = response();
      check(restored.includes('confirmed as proposed') && restored.includes('Tomorrow'), 'answer lost');
      $('.nw-respond').click();
      const reset = $('.nw-btn.danger');
      reset.click();
      reset.click();
      check($('#retry.todo') && $('#text.todo'), 'reset retained answers');
      $('[value="yes"]').click();
      check(response().includes('confirmed as proposed'), 'clicking a checked radio ignored');
      document.body.dataset.result = 'pass';
    }
  } catch (error) { document.body.dataset.result = String(error); }
});
</script>"""


class PlanAnswersTests(unittest.TestCase):
    @unittest.skipUnless(CHROMIUM, 'Chromium required for the standalone response sheet')
    def test_explicit_answers_survive_reload_and_reset(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            shutil.copy(RUNTIME, root)
            page = root / 'index.html'
            page.write_text(PAGE)
            result = subprocess.run([
                CHROMIUM, '--headless', '--disable-gpu', '--disable-background-networking',
                f'--user-data-dir={root / "profile"}', '--virtual-time-budget=3000',
                '--dump-dom', page.as_uri()
            ], capture_output=True, text=True, timeout=30)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn('data-result="pass"', result.stdout, result.stdout[:900])
