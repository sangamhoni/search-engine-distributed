#!/usr/bin/env -S python3 -u
"""Partitioner: route each line to the segment named by its integer key."""
import sys


def main():
    """Print the reducer index (the integer key) for each input line."""
    for line in sys.stdin:
        key, _, _ = line.partition("\t")
        print(int(key))


if __name__ == "__main__":
    main()
