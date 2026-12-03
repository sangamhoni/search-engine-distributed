#!/usr/bin/env python3
"""Map 3: identity mapper; the stream is already keyed by docid."""
import sys


def main():
    """Copy each input line to output unchanged."""
    for line in sys.stdin:
        sys.stdout.write(line)


if __name__ == "__main__":
    main()
