"""Finding email addresses and phone numbers with regular expressions."""
import re
from dataclasses import dataclass

EMAIL = "Email"
PHONE = "Phone"

# Persian and Arabic digits map one-to-one, so match positions stay the same.
_DIGITS = str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩", "0123456789" * 2)

_EMAIL_PATTERN = re.compile(
    r"""
    (?<![A-Za-z0-9_.%+@-])
    [A-Za-z0-9_%+-]+(?:\.[A-Za-z0-9_%+-]+)*        # local part
    @
    (?:[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?\.)+  # domain labels
    [A-Za-z]{2,}                                     # top-level domain
    (?![A-Za-z0-9_@-]|\.[A-Za-z0-9])
    """,
    re.VERBOSE,
)

_PHONE_PATTERN = re.compile(
    r"""
    (?<![A-Za-z0-9_+])(?<![0-9][-.])
    (?:
        989[0-9]{9}\+                   # 989123456789+
      | (?:\+98|98|0)9[0-9]{9}          # mobile
      | 0[1-8][0-9]-[0-9]{8}            # 021-12345678
      | \(0[1-8][0-9]\)\ ?[0-9]{8}      # (021) 12345678
    )
    (?![A-Za-z0-9_]|[-.][0-9])
    """,
    re.VERBOSE,
)


@dataclass(frozen=True)
class Contact:
    """One match and its position in the original text."""
    kind: str
    value: str
    start: int
    end: int


def _find(pattern, searched, original, kind):
    return [
        Contact(kind, original[m.start():m.end()], m.start(), m.end())
        for m in pattern.finditer(searched)
    ]


def extract_emails(text):
    return _find(_EMAIL_PATTERN, text, text, EMAIL)


def extract_phones(text):
    # Blank out emails first, so digits inside an address are not a phone.
    masked = _EMAIL_PATTERN.sub(lambda m: "x" * len(m.group()), text)
    return _find(_PHONE_PATTERN, masked.translate(_DIGITS), text, PHONE)


def extract_contacts(text):
    """Return all emails, then all phones, each in order of appearance."""
    return extract_emails(text) + extract_phones(text)
