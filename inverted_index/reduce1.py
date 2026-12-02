#!/usr/bin/env python3
"""Reduce 1: sum counts per (docid, term) into a term frequency."""
import sys
import itertools


def keyfunc(line):
    """Return the key (everything before the tab) from a key-value line."""
    return line.partition("\t")[0]


def main():
    """Group lines by '{docid} {term}' key and sum counts into tf."""
    for key, group in itertools.groupby(sys.stdin, keyfunc):
        tf = sum(int(line.partition("\t")[2]) for line in group)
        print(f"{key}\t{tf}")


if __name__ == "__main__":
    main()
