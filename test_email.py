import unittest
from email_validator import validate_email

class TestEmail(unittest.TestCase):

    def test_valid_email(self):
        self.assertTrue(validate_email("patient@gmail.com"))

    def test_missing_at(self):
        self.assertFalse(validate_email("patientgmail.com"))

    def test_missing_domain(self):
        self.assertFalse(validate_email("patient@"))

    def test_missing_name(self):
        self.assertFalse(validate_email("@gmail.com"))

    def test_missing_dot(self):
        self.assertFalse(validate_email("patient@gmail"))

    def test_empty_email(self):
        self.assertFalse(validate_email(""))

if __name__ == "__main__":
    unittest.main()
