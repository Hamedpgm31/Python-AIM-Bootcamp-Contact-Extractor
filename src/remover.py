"""Removing extracted contacts from text."""


def remove_contacts(text, contacts):
    """Cut out exactly the matched positions; everything else is untouched."""
    # Work from the end so earlier positions stay valid.
    for contact in sorted(contacts, key=lambda c: c.start, reverse=True):
        text = text[:contact.start] + text[contact.end:]
    return text
