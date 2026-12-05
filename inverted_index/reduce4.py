#!/usr/bin/env python3
"""Reduce 4: assemble the final inverted-index line for each term."""
import sys
import itertools


def keyfunc(line):
    r"""Return the term from a '{segment}\t{term} {docid} ...' line."""
    return line.partition("\t")[2].split(maxsplit=1)[0]


def main():
    """Group hits by term and emit 'term idf docid tf norm ...'."""
    for term, group in itertools.groupby(sys.stdin, keyfunc):
        idf = None
        hits = []
        for line in group:
            _, docid, tf, idf, norm = line.partition("\t")[2].split()
            hits.extend([docid, tf, norm])
        print(f"{term} {idf} " + " ".join(hits))


if __name__ == "__main__":
    main()
