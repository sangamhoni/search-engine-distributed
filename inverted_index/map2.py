#!/usr/bin/env python3
"""Map 2: re-key term-frequency records by term for idf computation."""
import sys


def main():
    r"""Read '{docid} {term}\t{tf}' and emit '{term}\t{docid} {tf}'."""
    for line in sys.stdin:
        key, _, tf = line.partition("\t")
        docid, _, term = key.partition(" ")
        print(f"{term}\t{docid} {tf.strip()}")


if __name__ == "__main__":
    main()
