#!/usr/bin/env python3
"""Map 1: parse each HTML document and emit one count per (docid, term)."""
import sys
import re
import bs4


def load_stopwords():
    """Load the stopword list from the local stopwords.txt file."""
    with open("stopwords.txt", "r", encoding="utf-8") as stopwords_file:
        return set(stopwords_file.read().split())


STOPWORDS = load_stopwords()


def clean(text):
    """Return the cleaned, stopword-filtered terms from text."""
    text = re.sub(r"[^a-zA-Z0-9 ]+", "", text)
    text = text.casefold()
    return [term for term in text.split() if term not in STOPWORDS]


def main():
    r"""Parse one document at a time and emit '{docid} {term}\t1' per term."""
    # Buffer a single document between <!DOCTYPE html> and </html>.  This is
    # O(1) memory with respect to the number of documents in the dataset.
    html = ""
    for line in sys.stdin:
        if "<!DOCTYPE html>" in line:
            html = line
        else:
            html += line
        if "</html>" not in line:
            continue
        soup = bs4.BeautifulSoup(html, "html.parser")
        doc_id = soup.find("meta", attrs={"cs4288_docid": True}).get(
            "cs4288_docid"
        )
        content = soup.find("html").get_text(separator=" ", strip=True)
        content = content.replace("\n", "")
        for term in clean(content):
            print(f"{doc_id} {term}\t1")


if __name__ == "__main__":
    main()
