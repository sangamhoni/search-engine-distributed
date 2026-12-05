"""Search server model: SQLite connection management."""
import sqlite3
import flask
import search


def dict_factory(cursor, row):
    """Convert a database row object to a dict keyed on column name."""
    return {
        col[0]: row[idx]
        for idx, col in enumerate(cursor.description)
    }


def get_db():
    """Open a database connection, reusing one per request context."""
    if "sqlite_db" not in flask.g:
        db_filename = search.app.config["DATABASE_FILENAME"]
        flask.g.sqlite_db = sqlite3.connect(str(db_filename))
        flask.g.sqlite_db.row_factory = dict_factory
        flask.g.sqlite_db.execute("PRAGMA foreign_keys = ON")
    return flask.g.sqlite_db


@search.app.teardown_appcontext
def close_db(error):
    """Commit and close the database connection at the end of a request."""
    # pylint: disable=unused-argument
    sqlite_db = flask.g.pop("sqlite_db", None)
    if sqlite_db is not None:
        sqlite_db.commit()
        sqlite_db.close()
