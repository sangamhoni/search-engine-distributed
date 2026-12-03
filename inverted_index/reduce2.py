#!/usr/bin/env python3
"""Reduce 2: compute idf per term and re-key each hit by docid."""
import sys
import math
import itertools


def load_doc_count():
    """Return N, the total document count, from total_document_count.txt."""
    with open("total_document_count.txt", "r", encoding="utf-8") as count_file:
        return int(count_file.read())


N = load_doc_count()


def keyfunc(line):
    r"""Return the term key from a '{term}\t{docid} {tf}' line."""
    return line.partition("\t")[0]


def main():
    r"""Group hits by term, compute idf, emit '{docid}\t{term} {tf} {idf}'."""
    for term, group in itertools.groupby(sys.stdin, keyfunc):
        hits = []
        for line in group:
            docid, _, tf = line.partition("\t")[2].partition(" ")
            hits.append((docid, tf.strip()))
        idf = math.log10(N / len(hits))
        for docid, tf in hits:
            print(f"{docid}\t{term} {tf} {idf}")


if __name__ == "__main__":
    main()
