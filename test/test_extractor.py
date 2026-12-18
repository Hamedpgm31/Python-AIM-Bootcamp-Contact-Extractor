import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from extractor import extract_contacts, extract_emails, extract_phones


def values(found):
    return [c.value for c in found]


class EmailTests(unittest.TestCase):
    def test_valid(self):
        for email in ("info@example.com", "daniyaliranmehr@gmail.com",
                      "ali.rezaei@sepehrtech.co.ir"):
            self.assertEqual(values(extract_emails(f"Mail: {email}.")), [email])

    def test_invalid(self):
        for text in ("ali@@test", "user@.com", "a..b@x.com", ".a@x.com",
                     "a@x", "a@x..com", "a@-x.com"):
            self.assertEqual(extract_emails(text), [], text)


class PhoneTests(unittest.TestCase):
    def test_valid(self):
        for phone in ("09123456789", "+989123456789", "989123456789+",
                      "021-12345678", "(021) 12345678", "۰۹۱۲۳۴۵۶۷۸۹"):
            self.assertEqual(values(extract_phones(f"Tel: {phone}.")), [phone])

    def test_invalid(self):
        for text in ("0912345", "091234567890", "2015", "8:00 to 16:00",
                     "12-09123456789", "id09123456789"):
            self.assertEqual(extract_phones(text), [], text)

    def test_digits_in_email_are_not_a_phone(self):
        found = extract_contacts("09123456789@example.com")
        self.assertEqual([c.kind for c in found], ["Email"])


if __name__ == "__main__":
    unittest.main()
