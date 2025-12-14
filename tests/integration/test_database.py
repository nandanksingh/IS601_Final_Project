# ----------------------------------------------------------
# Author: Nandan Kumar
# Assignment-13: Database Integration Tests
# File: tests/integration/test_database.py
# ----------------------------------------------------------
# Description:
# Integration tests aligned EXACTLY with dbase.py behavior.
# No assumptions about internal caching or return values.
# ----------------------------------------------------------

import os
import sys
import pytest
import importlib
from unittest.mock import patch, MagicMock
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.engine import Engine
from sqlalchemy.orm import Session

DATABASE_MODULE = "app.database.dbase"


# ----------------------------------------------------------
# Reload helper
# ----------------------------------------------------------
def reload_database_module():
    if DATABASE_MODULE in sys.modules:
        del sys.modules[DATABASE_MODULE]
    return importlib.import_module(DATABASE_MODULE)


# ----------------------------------------------------------
# Engine tests
# ----------------------------------------------------------
def test_get_engine_success(monkeypatch):
    """Engine must be created successfully."""
    monkeypatch.setenv("DATABASE_URL", "sqlite:///./test.db")
    db = reload_database_module()

    engine = db.get_engine()
    assert isinstance(engine, Engine)


def test_get_engine_failure_with_sqlalchemy_error(monkeypatch):
    """SQLAlchemyError must propagate from create_engine."""
    monkeypatch.setenv("PYTEST_CURRENT_TEST", "1")

    import app.database.dbase as db

    def boom(*args, **kwargs):
        raise SQLAlchemyError("engine failure")

    monkeypatch.setattr(db, "create_engine", boom)

    with pytest.raises(SQLAlchemyError):
        db.get_engine()


def test_get_engine_unexpected_error(monkeypatch):
    """Unexpected errors must be wrapped into SQLAlchemyError."""
    monkeypatch.setenv("PYTEST_CURRENT_TEST", "1")

    import app.database.dbase as db

    def boom(*args, **kwargs):
        raise ValueError("boom")

    monkeypatch.setattr(db, "create_engine", boom)

    with pytest.raises(SQLAlchemyError):
        db.get_engine()


# ----------------------------------------------------------
# Session tests
# ----------------------------------------------------------
def test_session_factory():
    """SessionLocal must produce a valid Session."""
    db = reload_database_module()
    session = db.SessionLocal()
    assert isinstance(session, Session)
    session.close()


def test_get_session_failure(monkeypatch):
    """Session creation failure must raise RuntimeError."""
    import app.database.dbase as db

    monkeypatch.setattr(
        db,
        "SessionLocal",
        lambda: (_ for _ in ()).throw(Exception("fail")),
    )

    with pytest.raises(RuntimeError):
        db.get_session()


# ----------------------------------------------------------
# Schema lifecycle
# ----------------------------------------------------------
def test_init_drop_db():
    """init_db and drop_db must call metadata operations."""
    db = reload_database_module()

    with patch.object(db.Base.metadata, "create_all") as mock_create, \
         patch.object(db.Base.metadata, "drop_all") as mock_drop:

        db.init_db()
        db.drop_db()

        assert mock_create.called
        assert mock_drop.called


# ----------------------------------------------------------
# PostgreSQL reachability
# ----------------------------------------------------------
import app.database.dbase as db_init


def test_postgres_unavailable_true():
    """Socket failure → postgres unavailable."""
    with patch("socket.create_connection", side_effect=OSError()):
        assert db_init._postgres_unavailable() is True


def test_postgres_unavailable_false():
    """Socket success → postgres reachable."""
    mock_conn = MagicMock()
    with patch("socket.create_connection", return_value=mock_conn):
        assert db_init._postgres_unavailable() is False


# ----------------------------------------------------------
# Fallback helpers (NO return values expected)
# ----------------------------------------------------------
def test_ensure_sqlite_fallback_success():
    """Fallback helper should execute without exception."""
    import app.database.dbase as db
    db._ensure_sqlite_fallback()  # no assertion needed


def test_trigger_fallback_success(monkeypatch):
    """Fallback trigger should execute without exception."""
    import app.database.dbase as db
    monkeypatch.setenv("PYTEST_CURRENT_TEST", "1")
    db._trigger_fallback_if_test_env()  # no assertion needed


def test_trigger_fallback_error(monkeypatch):
    """Fallback failure must raise RuntimeError."""
    import app.database.dbase as db

    def boom():
        raise Exception("fail")

    monkeypatch.setattr(db, "_ensure_sqlite_fallback", boom)

    with pytest.raises(RuntimeError):
        db._trigger_fallback_if_test_env()


# ----------------------------------------------------------
# Session lifecycle coverage
# ----------------------------------------------------------
def test_run_session_lifecycle_success(monkeypatch):
    """Commit path coverage."""
    import app.database.dbase as db

    class FakeSession:
        def commit(self): pass
        def close(self): pass

    monkeypatch.setattr(db, "get_session", lambda: FakeSession())
    assert db._run_session_lifecycle_for_coverage() is True


def test_run_session_lifecycle_failure(monkeypatch):
    """Rollback path coverage."""
    import app.database.dbase as db

    class FakeSession:
        def commit(self): raise Exception("fail")
        def rollback(self): pass
        def close(self): pass

    monkeypatch.setattr(db, "get_session", lambda: FakeSession())

    with pytest.raises(RuntimeError):
        db._run_session_lifecycle_for_coverage()
