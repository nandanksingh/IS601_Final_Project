# ----------------------------------------------------------
# Author: Nandan Kumar
# Assignment-13: Database Failure & Coverage Tests
# File: tests/integration/test_dbase.py
# ----------------------------------------------------------

import pytest
from unittest.mock import patch
import app.database.dbase as dbase
from sqlalchemy.exc import SQLAlchemyError


# ----------------------------------------------------------
# get_engine unexpected error
# ----------------------------------------------------------
def test_get_engine_unexpected_error(monkeypatch):
    monkeypatch.setenv("PYTEST_CURRENT_TEST", "1")

    def boom(*args, **kwargs):
        raise ValueError("boom")

    monkeypatch.setattr(dbase, "create_engine", boom)

    with pytest.raises(SQLAlchemyError):
        dbase.get_engine()


# ----------------------------------------------------------
# get_session failure
# ----------------------------------------------------------
def test_get_session_failure(monkeypatch):
    monkeypatch.setattr(
        dbase,
        "SessionLocal",
        lambda: (_ for _ in ()).throw(Exception())
    )

    with pytest.raises(RuntimeError):
        dbase.get_session()


# ----------------------------------------------------------
# init_db failure
# ----------------------------------------------------------
def test_init_db_failure(monkeypatch):
    monkeypatch.setattr(
        dbase.Base.metadata,
        "create_all",
        lambda *a, **k: (_ for _ in ()).throw(Exception())
    )

    with pytest.raises(RuntimeError):
        dbase.init_db()


# ----------------------------------------------------------
# drop_db failure
# ----------------------------------------------------------
def test_drop_db_failure(monkeypatch):
    monkeypatch.setattr(
        dbase.Base.metadata,
        "drop_all",
        lambda *a, **k: (_ for _ in ()).throw(Exception())
    )

    with pytest.raises(RuntimeError):
        dbase.drop_db()


# ----------------------------------------------------------
# fallback failure
# ----------------------------------------------------------
def test_trigger_fallback_failure(monkeypatch):
    monkeypatch.setattr(
        dbase,
        "_ensure_sqlite_fallback",
        lambda: (_ for _ in ()).throw(Exception())
    )

    with pytest.raises(RuntimeError):
        dbase._trigger_fallback_if_test_env()


# ----------------------------------------------------------
# session lifecycle — commit path
# ----------------------------------------------------------
def test_session_lifecycle_commit(monkeypatch):
    class FakeSession:
        def commit(self): pass
        def close(self): pass

    monkeypatch.setattr(dbase, "get_session", lambda: FakeSession())
    assert dbase._run_session_lifecycle_for_coverage() is True


# ----------------------------------------------------------
# session lifecycle — rollback path
# ----------------------------------------------------------
def test_session_lifecycle_rollback(monkeypatch):
    class FakeSession:
        def commit(self): raise Exception("fail")
        def rollback(self): pass
        def close(self): pass

    monkeypatch.setattr(dbase, "get_session", lambda: FakeSession())

    with pytest.raises(RuntimeError):
        dbase._run_session_lifecycle_for_coverage()
