"""Text File Analyzer - menu-driven entry point.  Usage: python main.py"""
from datetime import datetime

from analyzer import TextAnalyzer
from file_utils import EmptyFileError

MENU = """
===== TEXT FILE ANALYZER =====
1. Display file
2. Backup file
3. File statistics
4. Unique words
5. Word frequency
6. Search a word
7. Extract email IDs
8. Save report
0. Exit"""


def load_file():
    """Ask for a file name until one loads. Blank input quits."""
    while True:
        name = input("Enter file name:\n>> ").strip()
        if not name:
            return None
        try:
            return TextAnalyzer(name)
        except FileNotFoundError:
            print(f"File not found: '{name}'. Please try again.")
        except EmptyFileError:
            print("The file is empty. Please choose another file.")
        except (ValueError, OSError) as err:
            print(f"Could not read the file: {err}")


def do_backup(an):
    target = input("Enter backup file name:\n>> ").strip()
    if not target:
        print("File name cannot be empty.")
        return
    try:
        an.backup(target)
        print(f"Backup created: {target}")
    except (FileExistsError, ValueError, OSError) as err:
        print(f"Backup failed: {err}")


def do_search(an):
    query = input("Enter word:\n>> ")
    try:
        word, count = an.search(query)
        print(f"'{word}' occurs {count} time{'s' if count != 1 else ''}.")
    except ValueError as err:
        print(err)


def do_report(an):
    default = datetime.now().strftime("report_%Y%m%d_%H%M%S.txt")
    target = input(f"Enter report file name (blank for {default}):\n>> ").strip() or default
    try:
        an.save_report(target)
        print(f"Report saved to {target}")
    except (FileExistsError, ValueError, OSError) as err:
        print(f"Could not save report: {err}")


def main():
    an = load_file()
    if an is None:
        print("No file chosen. Goodbye.")
        return
    actions = {
        1: lambda: print(an.text),
        2: lambda: do_backup(an),
        3: lambda: print("\n".join(f"{k:<11}: {v}" for k, v in an.stats().items())),
        4: lambda: print(", ".join(an.unique_words())),
        5: lambda: (print("\n".join(f"{w:<15}{c}" for w, c in an.frequency())),
                    print("\nTop 5 words:"),
                    print("\n".join(f"{i}. {w} ({c})" for i, (w, c) in enumerate(an.top(), 1)))),
        6: lambda: do_search(an),
        7: lambda: print("\n".join(an.emails) if an.emails else "No email IDs found."),
        8: lambda: do_report(an),
    }
    while True:
        print(MENU)
        try:
            choice = int(input("Enter your choice:\n>> ").strip())
            if not 0 <= choice <= 8:
                raise ValueError
        except ValueError:
            print("Invalid choice. Please enter a number from 0 to 8.")
            continue
        except (EOFError, KeyboardInterrupt):
            choice = 0
        if choice == 0:
            print("Thank you for using Text File Analyzer.")
            break
        actions[choice]()


if __name__ == "__main__":
    main()
