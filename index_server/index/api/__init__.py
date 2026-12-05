"""Index server REST API package."""
# Importing main registers the Flask routes and exposes load_index.
from index.api.main import load_index  # noqa: F401  pylint: disable=unused-import
