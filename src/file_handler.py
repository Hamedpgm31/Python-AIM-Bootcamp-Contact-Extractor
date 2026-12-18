"""Reading and safely rewriting text files."""
import os
import shutil
import tempfile
from pathlib import Path


class FileError(Exception):
    """A file problem with a message that can be shown to the user."""


def read_text_file(path):
    """Return the content of a UTF-8 .txt file, keeping its line endings."""
    path = Path(path)
    if path.suffix.lower() != ".txt":
        raise FileError("Please enter a .txt file.")
    try:
        with open(path, encoding="utf-8", newline="") as file:
            return file.read()
    except FileNotFoundError:
        raise FileError(f"File not found: {path}")
    except UnicodeDecodeError:
        raise FileError("The file is not valid UTF-8 text.")
    except OSError as error:
        raise FileError(f"Could not open the file: {error}")


def write_text_file(path, content):
    """Replace the file atomically, so a failure never leaves it half written."""
    path = Path(path).resolve()
    temp_name = None
    try:
        with tempfile.NamedTemporaryFile(
            "w", encoding="utf-8", newline="", dir=path.parent, delete=False
        ) as temp:
            temp_name = temp.name
            temp.write(content)
        shutil.copymode(path, temp_name)
        os.replace(temp_name, path)
    except OSError as error:
        if temp_name and os.path.exists(temp_name):
            os.remove(temp_name)
        raise FileError(f"Could not update the file: {error}")
