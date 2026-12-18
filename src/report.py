"""Formatting the console report."""
from extractor import EMAIL, PHONE


def build_report(contacts):
    lines = ["===== Contact Report ====="]
    for title, kind in (("Emails", EMAIL), ("Phone numbers", PHONE)):
        values = [c.value for c in contacts if c.kind == kind]
        lines.append(f"{title} found: {len(values)}")
        lines.extend(f"  {i}. {value}" for i, value in enumerate(values, 1))
    return "\n".join(lines)
