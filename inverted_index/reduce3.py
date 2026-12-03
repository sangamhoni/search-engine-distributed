#!/usr/bin/env python3
"""Reduce 3: compute each document's tf-idf normalization factor."""
import sys
import math
import itertools


def keyfunc(line):
    r"""Return the docid key from a '{docid}\t{term} {tf} {idf}' line."""
    return line.partition("\t")[0]


def main():
    """Group hits by docid, compute norm, emit each hit with norm appended."""
    for docid, group in itertools.groupby(sys.stdin, keyfunc):
        hits = []
        total = 0.0
        for line in group:
            term, tf, idf = line.partition("\t")[2].split()
            total += (int(tf) * float(idf)) ** 2
            hits.append((term, tf, idf))
        norm = math.sqrt(total)
        for term, tf, idf in hits:
            print(f"{docid}\t{term} {tf} {idf} {norm}")


if __name__ == "__main__":
    main()
