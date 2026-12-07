"""Text processing helpers: cleaning, counting and email extraction."""
import re

EMAIL_PATTERN = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")
# a word = letters/digits, may contain ' or - inside (don't, well-known)
WORD_PATTERN = re.compile(r"[a-z0-9]+(?:['’-][a-z0-9]+)*")


def extract_emails(text):
    """Unique email IDs in order of first appearance (case-insensitive)."""
    seen, result = set(), []
    for match in EMAIL_PATTERN.findall(text):
        if match.lower() not in seen:
            seen.add(match.lower())
            result.append(match)
    return result


def remove_emails(text):
    return EMAIL_PATTERN.sub(" ", text)


def clean_words(text):
    """Lower-case words with surrounding punctuation removed; emails removed first."""
    return WORD_PATTERN.findall(remove_emails(text).lower())


def count_lines(text):
    return len(text.splitlines())


def count_characters(text):
    """Every character, including spaces and newlines."""
    return len(text)


def unique_sorted(words):
    return sorted(set(words))


def word_frequency(words):
    freq = {}
    for w in words:
        freq[w] = freq.get(w, 0) + 1
    return freq


def sorted_frequency(freq):
    """List of (word, count): most frequent first, ties alphabetical."""
    return sorted(freq.items(), key=lambda item: (-item[1], item[0]))


def top_words(freq, n=5):
    return sorted_frequency(freq)[:n]


def search_word(freq, query):
    """Return (cleaned_word, count). Raises ValueError if query is not one word."""
    tokens = WORD_PATTERN.findall(query.lower())
    if len(tokens) != 1:
        raise ValueError("Please enter a single word.")
    return tokens[0], freq.get(tokens[0], 0)
