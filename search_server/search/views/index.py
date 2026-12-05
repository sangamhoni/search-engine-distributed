"""Search server index view: query form and ranked results."""
import threading
import heapq
import itertools
import urllib.parse
import flask
import requests
import search
from search.model import get_db


def fetch_hits(url, params, results):
    """Query one Index Server segment and append its hit list to results."""
    response = requests.get(url, params=params, timeout=10)
    results.append(response.json()["hits"])


def search_segments(query, weight):
    """Fan out to every Index Server segment in parallel and merge top hits."""
    params = {"q": query, "w": weight}
    results = []
    threads = []
    for url in search.app.config["SEARCH_INDEX_SEGMENT_API_URLS"]:
        thread = threading.Thread(
            target=fetch_hits, args=(url, params, results)
        )
        threads.append(thread)
        thread.start()
    for thread in threads:
        thread.join()
    merged = heapq.merge(
        *results, key=lambda hit: hit["score"], reverse=True
    )
    return list(itertools.islice(merged, 10))


def lookup_docs(hits):
    """Attach title, url, and summary from the database to each hit."""
    database = get_db()
    docs = []
    for hit in hits:
        row = database.execute(
            "SELECT title, summary, url FROM documents WHERE docid = ?",
            (hit["docid"],),
        ).fetchone()
        docs.append({
            "title": row["title"],
            "url": row["url"],
            "url_text": urllib.parse.unquote(row["url"]),
            "summary": row["summary"] or "No summary available",
        })
    return docs


@search.app.route("/")
def index():
    """Render the search form, plus results when a query is submitted."""
    query = flask.request.args.get("q")
    weight = flask.request.args.get("w", "0.5")
    docs = None
    if query is not None:
        docs = lookup_docs(search_segments(query, weight))
    return flask.render_template(
        "index.html", query=query or "", weight=weight, docs=docs,
    )
