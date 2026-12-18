"""Program flow: ask, extract, report, save, then remove."""
from pathlib import Path

from excel_writer import save_to_excel
from extractor import extract_contacts
from file_handler import FileError, read_text_file, write_text_file
from remover import remove_contacts
from report import build_report

OUTPUT_DIR = Path(__file__).resolve().parent.parent / "output"


def process_file(path, output_dir=OUTPUT_DIR):
    """Process one file. The text file changes only after Excel is saved."""
    text = read_text_file(path)
    contacts = extract_contacts(text)
    print(build_report(contacts))
    if not contacts:
        print("No contacts found. Nothing was saved or changed.")
        return None
    excel_path = save_to_excel(contacts, output_dir, Path(path).stem)
    print(f"Saved to: {excel_path}")
    write_text_file(path, remove_contacts(text, contacts))
    print("Contacts were removed from the text file.")
    return excel_path


def run():
    """Keep asking until a file is processed or the user quits."""
    while True:
        # Quotes appear when a file is dragged into the terminal.
        name = input("Enter the .txt file path (or q to quit): ").strip().strip("\"'")
        if name.lower() == "q":
            return
        try:
            process_file(name)
            return
        except FileError as error:
            print(f"Error: {error}")
        except Exception as error:  # the program must never crash
            print(f"Unexpected error: {error}")
