# Text File Analyzer

A menu-driven Python program that reads a text file, backs it up, analyses its words, extracts
email IDs with a regular expression and saves a timestamped report. Standard library only.

## Run
```bash
python main.py
```
Enter a file name (try `sample.txt`), then choose from the menu. Option `0` exits.

## Files
| File | Purpose |
|---|---|
| `main.py` | Menu loop, prompts, input validation |
| `analyzer.py` | `TextAnalyzer` class (statistics, frequency, search, report) |
| `text_utils.py` | Word cleaning, counting and email regex (user-defined module) |
| `file_utils.py` | Reading, backup and saving without overwriting (user-defined module) |
| `sample.txt` | Input file: 8 lines, 3 made-up email IDs |
| `sample_backup.txt` | Backup created by option 2 (identical to `sample.txt`) |
| `report_20261207_111008.txt` | Report created by option 8 |
| `empty.txt` | Empty file used to test error handling |
| `screenshots/` | Output screenshots |
| `REPORT.md` | Short project report |

## Counting rules
Case is ignored; punctuation around words is removed; email IDs are removed before splitting the
text into words; characters include spaces and newlines.

## Screenshots
| | |
|---|---|
| ![](screenshots/01_display_and_backup.png) | Options 1 and 2: display, backup, and refusal to overwrite |
| ![](screenshots/02_statistics_and_unique_words.png) | Options 3 and 4: statistics and unique words |
| ![](screenshots/03_frequency_and_search.png) | Options 5 and 6: frequency, top 5, word search |
| ![](screenshots/04_emails_and_report.png) | Options 7 and 8: emails and saved report |
| ![](screenshots/05_error_handling.png) | Missing file, empty file, invalid choices |
