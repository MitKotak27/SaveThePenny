# Project Report: Text File Analyzer

## 1. Problem
Given any text file, a user should be able to view it, back it up, get word statistics, search for a
word, extract email IDs and save everything in a dated report, through a menu that keeps running until
the user exits. The original file must never be changed, and bad input must not crash the program.

## 2. Method
- **Structure:** `main.py` holds the menu; the `TextAnalyzer` class in `analyzer.py` stores the text and results;
  `text_utils.py` has the pure text functions; `file_utils.py` handles reading, copying and writing.
- **Word cleaning:** the text is processed in this order. (1) Email IDs are matched with a regular expression
  and removed. (2) The rest is lower-cased. (3) A second regex picks out words made of letters and digits
  (apostrophes and hyphens inside a word are kept, e.g. *don't*), which drops punctuation around words.
- **Counting:** lines use `splitlines()`, characters use `len(text)` so spaces and newlines are included, and
  word frequency is a dictionary (`word -> count`). The top five are sorted by count, then alphabetically.
- **Email regex:** `[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}`. Duplicates are removed.
- **Files:** the backup uses `shutil.copy2`; the report is written with open mode `"x"` (fails if the file exists).
  Both refuse to use the original file's name or an existing file, so nothing is ever overwritten.
- **Report:** includes the current date and time from `datetime.now()`.
- **Errors handled:** missing file, empty (or blank) file, non-text file, invalid menu choice, empty or multi-word
  search, existing backup or report name, unwritable path.

## 3. Results
Tested on `sample.txt`:

| Measure | Result |
|---|---|
| Lines / words / characters | 8 / 75 / 566 |
| Unique words | 56 |
| Top 5 words | python (5), and (4), is (3), to (3), for (2) |
| Search "Python" / "JAVA" | 5 times / 0 times |
| Emails found | info@example.com, maya.rao@learnpython.org, billing_team+python@school-demo.co.in |

The example in the problem statement (`Python is easy. Python is powerful.` + `info@example.com`) gives
2 lines, 7 words, unique words `contact, easy, is, powerful, python` and `'python' occurs 2 times`, as expected.

| Test | Outcome |
|---|---|
| Normal file | All 8 options work; report saved with timestamp |
| Wrong file name (`missing.txt`) | "File not found" and asks again |
| Empty file (`empty.txt`) | "The file is empty" and asks again |
| Choices `9`, `abc`, `-1` | "Invalid choice. Please enter a number from 0 to 8." |
| Backup/report named like the original, or existing name | Refused; `sample.txt` unchanged (checksums of `sample.txt` and `sample_backup.txt` match) |

Screenshots of each test are in `screenshots/`.

## 4. Conclusion
The program meets all functional and technical requirements. Removing email IDs before splitting
keeps fragments like `example` and `com` out of the word counts, and writing files in "create only" mode
makes it impossible to overwrite the original by mistake. Limitations: it reads UTF-8 text only, and words with
digits count as words. A possible extension is analysing several files or ignoring common stop words
(*the, and, is*) in the top-five list.
