#!/usr/bin/env python3
"""Reduce 0: sum per-document counts and print the total document count."""
import sys


def main():
    """Sum the counts from stdin and print the total as a single integer."""
    total = 0
    for line in sys.stdin:
        total += int(line.partition("\t")[2])
    print(total)


if __name__ == "__main__":
    main()
