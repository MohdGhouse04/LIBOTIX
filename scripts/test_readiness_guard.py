"""Harmless, in-memory checks for the manual readiness guard."""
import unittest
from readiness_guard import inspect


class GuardTests(unittest.TestCase):
    def test_clean_and_successful(self):
        self.assertEqual(inspect(['docs/README.md'], [b'ordinary text'], 0), [])

    def test_protected_change_requires_review(self):
        self.assertTrue(any('Protected' in x for x in inspect(['reference/api/schemas/events.json'], [], 0)))

    def test_missing_progress_detected(self):
        self.assertTrue(any('progress' in x for x in inspect(['apps/api/example.py'], [], 0)))
        self.assertEqual(inspect(['apps/api/example.py', 'docs/PROGRESS.md'], [], 0), [])

    def test_synthetic_credential_detected_without_echo(self):
        fake = b'ghp_' + b'A' * 36
        result = inspect([], [fake], 0)
        self.assertTrue(result)
        self.assertNotIn(fake.decode(), ' '.join(result))

    def test_failed_verification_detected(self):
        self.assertTrue(any('verification failed' in x for x in inspect([], [], 1)))


if __name__ == '__main__':
    unittest.main()
