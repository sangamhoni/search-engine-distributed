"""Search server package: create the Flask app and load configuration."""
import flask

app = flask.Flask(__name__)
app.config.from_object("search.config")

# noqa / disable: imported for side effects (DB teardown registration).
import search.model  # noqa: E402,F401  pylint: disable=wrong-import-position,unused-import
