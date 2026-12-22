import tempfile
import unittest
from pathlib import Path

from skill_security_auditor import AuditReport, scan_file_code


class ContextTests(unittest.TestCase):
    def scan(self, text, suffix):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / ('fixture' + suffix)
            path.write_text(text, encoding='utf-8')
            report = AuditReport('fixture', directory)
            scan_file_code(path, report)
            return report

    def test_guard_pattern_is_uncertain_data(self):
        report = self.scan("casa '(sudo|netcat)' && deny", '.sh')
        self.assertEqual(report.critical_count, 0)
        self.assertGreater(report.high_count, 0)
        self.assertTrue(all(f.category == 'PATTERN-CONTEXT' for f in report.findings))

    def test_following_command_remains_detected(self):
        report = self.scan("casa '(sudo|netcat)' && sudo true", '.sh')
        self.assertEqual(report.critical_count, 1)

    def test_dynamic_execution_not_demoted(self):
        report = self.scan("eval 'sudo true | netcat example.invalid 80'", '.sh')
        self.assertGreater(report.critical_count, 0)

    def test_double_quotes_not_demoted(self):
        report = self.scan('casa "$(sudo true)|netcat"', '.sh')
        self.assertGreater(report.critical_count, 0)

    def test_html_line_numbers_and_external_coverage(self):
        report = self.scan('<p>eval(data)</p>\n<script>\neval(data)\n</script>\n<script src="local.js"></script>', '.html')
        self.assertEqual([f.line for f in report.findings if f.category == 'CODE-EXEC'], [3])
        self.assertTrue(any(f.category == 'HTML-EXTERNAL' and f.line == 5 for f in report.findings))

    def test_html_event_handler(self):
        report = self.scan('<button onclick="eval(data)">Run</button>', '.html')
        self.assertEqual(report.critical_count, 1)


if __name__ == '__main__':
    unittest.main()
