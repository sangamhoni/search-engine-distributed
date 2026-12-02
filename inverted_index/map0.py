#!/usr/bin/env python3
"""Map 0: emit a count for each document in the collection."""
import sys


# Each document contains exactly one "<!DOCTYPE html>" tag, so emit one count
# per occurrence.  A single fixed key sends every count to one reducer.  The
# key "doccount" is chosen so that Madoop's md5 partitioner, with the default 4
# reducers, places the single group in part-00000 -- the file pipeline.sh
# copies to total_document_count.txt.
for line in sys.stdin:
    if "<!DOCTYPE html>" in line:
        print("doccount\t1")
