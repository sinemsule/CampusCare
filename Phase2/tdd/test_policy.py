import unittest
from policy import can_update

class AuthorizationTests(unittest.TestCase):
    def test_assigned_technician(self):
        self.assertTrue(can_update("tech", "A", "A"))

    def test_different_technician(self):
        self.assertFalse(can_update("tech", "B", "A"))

    def test_reporter_with_same_id(self):
        self.assertFalse(can_update("reporter", "A", "A"))

    def test_missing_ids(self):
        for value in (None, "", "  "):
            with self.subTest(value=value):
                self.assertFalse(can_update("tech", value, value))
