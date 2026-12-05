"""Index server REST API routes, index loading, and query scoring."""
import re
import math
from pathlib import Path
from collections import Counter
import flask
import index


# In-memory data, loaded once at startup.
INVERTED_INDEX = {}   # term -> {"idf": float, "postings": {docid: (tf, norm)}}
PAGERANK = {}         # docid (int) -> pagerank score (float)
STOPWORDS = set()     # set of stopword strings


def load_index():
    """Load the inverted index segment, pagerank, and stopwords into memory."""
    index_dir = Path(index.__file__).resolve().parent

    with open(index_dir/"stopwords.txt", encoding="utf-8") as stopwords_file:
        STOPWORDS.update(stopwords_file.read().split())

    with open(index_dir/"pagerank.out", encoding="utf-8") as pagerank_file:
        for line in pagerank_file:
            docid, score = line.split(",")
            PAGERANK[int(docid)] = float(score)

    with open(index.app.config["INDEX_PATH"], encoding="utf-8") as index_file:
        for line in index_file:
            fields = line.split()
            term, idf = fields[0], float(fields[1])
            postings = {}
            tail = fields[2:]
            for i in range(0, len(tail), 3):
                docid = int(tail[i])
                postings[docid] = (int(tail[i + 1]), float(tail[i + 2]))
            INVERTED_INDEX[term] = {"idf": idf, "postings": postings}


def clean(text):
    """Return the cleaned, stopword-filtered query terms."""
    text = re.sub(r"[^a-zA-Z0-9 ]+", "", text)
    text = text.casefold()
    return [term for term in text.split() if term not in STOPWORDS]


def score_hits(terms, weight):
    """Return hits for an AND query, scored by weighted tf-idf + PageRank."""
    # Every query term must be in the index, or no doc contains them all.
    if not terms or any(term not in INVERTED_INDEX for term in terms):
        return []

    # AND semantics: documents containing every query term.
    docsets = [set(INVERTED_INDEX[term]["postings"]) for term in set(terms)]
    candidates = set.intersection(*docsets)

    # Query tf-idf vector and its magnitude.
    query_tf = Counter(terms)
    query_vec = {
        term: count * INVERTED_INDEX[term]["idf"]
        for term, count in query_tf.items()
    }
    query_norm = math.sqrt(
        sum(weight_i**2 for weight_i in query_vec.values())
    )

    results = []
    for docid in candidates:
        dot = 0.0
        doc_norm = 1.0
        for term in query_tf:
            tf_d, doc_norm = INVERTED_INDEX[term]["postings"][docid]
            dot += query_vec[term] * (tf_d * INVERTED_INDEX[term]["idf"])
        denom = query_norm * doc_norm
        score = weight * PAGERANK.get(docid, 0.0)
        if denom:
            score += (1 - weight) * dot / denom
        results.append({"docid": docid, "score": score})

    results.sort(key=lambda hit: hit["score"], reverse=True)
    return results


@index.app.route("/api/v1/")
def services():
    """Return the list of available API services."""
    return flask.jsonify({
        "hits": "/api/v1/hits/",
        "url": "/api/v1/",
    })


@index.app.route("/api/v1/hits/")
def hits():
    """Return ranked hits for the query q with optional PageRank weight w."""
    weight_arg = flask.request.args.get("w")
    weight = float(weight_arg) if weight_arg else 0.5
    terms = clean(flask.request.args.get("q", ""))
    return flask.jsonify({"hits": score_hits(terms, weight)})
