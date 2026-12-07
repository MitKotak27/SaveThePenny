"""File handling helpers: reading, backing up and saving (never overwrite)."""
import os
import shutil


class EmptyFileError(Exception):
    """Raised when the chosen file has no text in it."""


def read_file(path):
    """Return the text of a file. Raises FileNotFoundError, EmptyFileError, ValueError."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            text = f.read()
    except UnicodeDecodeError:
        raise ValueError("The file is not a readable UTF-8 text file.")
    if not text.strip():
        raise EmptyFileError("The file is empty.")
    return text


def _check_target(source, target):
    if os.path.exists(target) and os.path.samefile(source, target):
        raise ValueError("The new file must have a different name from the original file.")
    if os.path.exists(target):
        raise FileExistsError(f"'{target}' already exists. Choose a different name.")


def backup_file(source, target):
    """Copy source to target. Refuses to touch the original or an existing file."""
    _check_target(source, target)
    shutil.copy2(source, target)


def save_text(source, target, content):
    """Write content to a NEW file (mode 'x' fails if the file already exists)."""
    _check_target(source, target)
    with open(target, "x", encoding="utf-8") as f:
        f.write(content)
