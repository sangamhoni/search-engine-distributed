#!/usr/bin/env python3
"""Map 4: key each hit by its segment (docid % 3) for final assembly."""
import sys


def main():
    r"""Re-key a hit by its segment: emit '{segment}\t{term} {docid} ...'."""
    for line in sys.stdin:
        docid, _, value = line.partition("\t")
        term, tf, idf, norm = value.split()
        segment = int(docid) % 3
        print(f"{segment}\t{term} {docid} {tf} {idf} {norm}")


if __name__ == "__main__":
    main()
