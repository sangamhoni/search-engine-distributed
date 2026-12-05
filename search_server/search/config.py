"""Search server configuration."""

# REST API URLs for each Index Server segment. Unit tests override this.
SEARCH_INDEX_SEGMENT_API_URLS = [
    "http://localhost:9000/api/v1/hits/",
    "http://localhost:9001/api/v1/hits/",
    "http://localhost:9002/api/v1/hits/",
]

# Path to the document-metadata database (relative to the run directory).
DATABASE_FILENAME = "var/search.sqlite3"
