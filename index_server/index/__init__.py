"""Index server package: create the Flask app and load the index once."""
import os
from pathlib import Path
import flask

app = flask.Flask(__name__)

INDEX_DIR = Path(__file__).parent/"inverted_index"
app.config["INDEX_PATH"] = os.getenv(
    "INDEX_PATH",
    str(INDEX_DIR/"inverted_index_1.txt"),
)

import index.api  # noqa: E402  pylint: disable=wrong-import-position

# Load inverted index, stopwords, and pagerank into memory once.
index.api.load_index()
