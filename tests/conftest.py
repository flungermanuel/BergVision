"""A fake database for tests: it records every SQL call instead of running it."""

import psycopg
import pytest


class FakeDatabase:
    def __init__(self):
        self.connections = 0
        self.executed = []
        self.rowcount = 1

    def connect(self, **kwargs):
        self.connections += 1
        return self

    def __enter__(self):
        return self

    def __exit__(self, *error):
        return False

    def execute(self, sql, params=None):
        self.executed.append((sql, params))
        return self

    def fetchone(self):
        return (1,)  # the new fetch_id

    def calls(self, statement_start):
        """Parameters of all statements that begin with `statement_start`."""
        return [p for sql, p in self.executed if sql.strip().startswith(statement_start)]


@pytest.fixture
def database(monkeypatch):
    fake = FakeDatabase()
    monkeypatch.setattr(psycopg, "connect", fake.connect)
    return fake


@pytest.fixture(autouse=True)
def station(monkeypatch):
    """The station configuration the pod gets from the ConfigMap."""
    monkeypatch.setenv("STATION_ID", "11127")
    monkeypatch.setenv("STATION_NAME", "OBERGURGL")
