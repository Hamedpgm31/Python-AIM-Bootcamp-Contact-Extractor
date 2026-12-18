"""Saving contacts to an Excel file."""
from itertools import count
from pathlib import Path

from openpyxl import Workbook

from file_handler import FileError


def _free_path(folder, stem):
    """Never overwrite an older export: it may be the only copy of its data."""
    path = folder / f"{stem}.xlsx"
    for number in count(2):
        if not path.exists():
            return path
        path = folder / f"{stem}_{number}.xlsx"


def save_to_excel(contacts, folder, stem):
    """Write Type/Value rows and return the path of the new file."""
    try:
        folder = Path(folder)
        folder.mkdir(parents=True, exist_ok=True)
        path = _free_path(folder, stem)
        workbook = Workbook()
        sheet = workbook.active
        sheet.title = "Contacts"
        sheet.append(["Type", "Value"])
        for contact in contacts:
            sheet.append([contact.kind, contact.value])
        sheet.column_dimensions["A"].width = 10
        sheet.column_dimensions["B"].width = 40
        workbook.save(path)
        return path
    except OSError as error:
        raise FileError(f"Could not save the Excel file: {error}")
