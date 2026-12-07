"""TextAnalyzer class: holds one file's text and its analysis results."""
from datetime import datetime

import file_utils
import text_utils


class TextAnalyzer:
    def __init__(self, path):
        self.path = path
        self.text = file_utils.read_file(path)
        self.emails = text_utils.extract_emails(self.text)
        self.words = text_utils.clean_words(self.text)
        self.freq = text_utils.word_frequency(self.words)

    def stats(self):
        return {"Lines": text_utils.count_lines(self.text),
                "Words": len(self.words),
                "Characters": text_utils.count_characters(self.text)}

    def unique_words(self):
        return text_utils.unique_sorted(self.words)

    def frequency(self):
        return text_utils.sorted_frequency(self.freq)

    def top(self, n=5):
        return text_utils.top_words(self.freq, n)

    def search(self, query):
        return text_utils.search_word(self.freq, query)

    def backup(self, target):
        file_utils.backup_file(self.path, target)

    def report_text(self):
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        s = self.stats()
        lines = ["===== TEXT FILE ANALYZER REPORT =====",
                 f"Generated : {now}",
                 f"File      : {self.path}", "",
                 "FILE STATISTICS"]
        lines += [f"{k:<11}: {v}" for k, v in s.items()]
        lines += ["", f"UNIQUE WORDS ({len(self.freq)})", ", ".join(self.unique_words()),
                  "", "WORD FREQUENCY"]
        lines += [f"{w:<15}{c}" for w, c in self.frequency()]
        lines += ["", "TOP 5 WORDS"]
        lines += [f"{i}. {w} ({c})" for i, (w, c) in enumerate(self.top(), 1)]
        lines += ["", f"EMAIL IDS ({len(self.emails)})"]
        lines += self.emails or ["None found"]
        return "\n".join(lines) + "\n"

    def save_report(self, target):
        file_utils.save_text(self.path, target, self.report_text())
