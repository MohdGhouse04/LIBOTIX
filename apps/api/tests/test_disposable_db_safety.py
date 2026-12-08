"""Regression tests proving destructive DB guards reject unowned, shared, and mismatched DBs."""

from __future__ import annotations

import os
import sys
from datetime import UTC, datetime
from pathlib import Path
from typing import Self

import pytest
from sqlalchemy import text

sys.path.insert(0, str(Path(__file__).resolve().parent))

from disposable_db import (
    DisposableDatabaseManager,
    OwnedDisposableDatabase,
    UnsafeDatabaseError,
    generate_disposable_db_name,
)


class _RecordingConnection:
    def __init__(
        self,
        *,
        actual_db: str,
        owner_row: tuple[str, str, str] | None,
        executed_sql: list[str],
        raise_on_owner_query: bool = False,
    ) -> None:
        self._actual_db = actual_db
        self._owner_row = owner_row
        self._executed_sql = executed_sql
        self._raise_on_owner_query = raise_on_owner_query

    def __enter__(self) -> Self:
        return self

    def __exit__(self, *_args: object) -> None:
        return None

    def execute(self, stmt, _params=None):  # type: ignore[no-untyped-def]
        sql = str(stmt)
        self._executed_sql.append(sql)

        class _Result:
            def __init__(self, scalar_val=None, row_val=None) -> None:
                self._scalar = scalar_val
                self._row = row_val

            def scalar_one(self):
                return self._scalar

            def fetchone(self):
                return self._row

        if "SELECT current_database()" in sql:
            return _Result(scalar_val=self._actual_db)
        if "FROM _libotix_disposable_db_owner" in sql:
            if self._raise_on_owner_query:
                raise OSError("connection lost")
            return _Result(row_val=self._owner_row)
        return _Result()


class _RecordingEngine:
    def __init__(
        self,
        *,
        actual_db: str,
        owner_row: tuple[str, str, str] | None,
        executed_sql: list[str],
        raise_on_owner_query: bool = False,
    ) -> None:
        self._conn = _RecordingConnection(
            actual_db=actual_db,
            owner_row=owner_row,
            executed_sql=executed_sql,
            raise_on_owner_query=raise_on_owner_query,
        )

    def connect(self) -> _RecordingConnection:
        return self._conn

    def dispose(self) -> None:
        return None


def _fake_handle(db_name: str, *, session_id: str = "s1") -> OwnedDisposableDatabase:
    return OwnedDisposableDatabase(
        db_name=db_name,
        db_url=f"postgresql+psycopg://127.0.0.1:5432/{db_name}",
        ownership_token="tok-" + "a" * 28,
        session_id=session_id,
        created_at=datetime.now(UTC),
    )


@pytest.mark.parametrize(
    "forbidden_name",
    [
        "libotix_production",
        "libotix_prod",
        "libotix_dev",
        "libotix_shared_staging",
        "customer_orders",
        "libotix_test",
        "my_other_test_db",
        "postgres",
    ],
)
def test_rejects_production_dev_arbitrary_and_generic_test_names_without_sql(
    forbidden_name: str,
) -> None:
    executed_sql: list[str] = []
    mgr = DisposableDatabaseManager(
        maintenance_url="postgresql+psycopg://127.0.0.1:5432/postgres",
        environment={"LIBOTIX_DATABASE_URL": "postgresql+psycopg://127.0.0.1:5432/libotix_dev"},
        engine_factory=lambda url, **kw: _RecordingEngine(
            actual_db=forbidden_name,
            owner_row=(forbidden_name, "tok-" + "a" * 28, "s1"),
            executed_sql=executed_sql,
        ),
    )
    handle = _fake_handle(forbidden_name)
    with pytest.raises(UnsafeDatabaseError):
        mgr.drop_owned_database(handle)
    assert not any("DROP" in s.upper() or "TRUNCATE" in s.upper() for s in executed_sql)


def test_rejects_disposable_looking_db_not_owned_by_current_session() -> None:
    executed_sql: list[str] = []
    other_disposable = generate_disposable_db_name()
    mgr = DisposableDatabaseManager(
        maintenance_url="postgresql+psycopg://127.0.0.1:5432/postgres",
        environment={},
        engine_factory=lambda url, **kw: _RecordingEngine(
            actual_db=other_disposable,
            owner_row=(other_disposable, "tok-wrong", "other-session"),
            executed_sql=executed_sql,
        ),
    )
    unowned_handle = _fake_handle(other_disposable)
    with pytest.raises(UnsafeDatabaseError):
        mgr.drop_owned_database(unowned_handle)
    assert not any("DROP" in s.upper() for s in executed_sql)


def test_rejects_configured_app_or_test_env_database_and_identity_mismatch() -> None:
    executed_sql: list[str] = []
    valid_name = generate_disposable_db_name()
    mgr = DisposableDatabaseManager(
        maintenance_url="postgresql+psycopg://127.0.0.1:5432/postgres",
        environment={
            "LIBOTIX_TEST_DATABASE_URL": f"postgresql+psycopg://127.0.0.1:5432/{valid_name}"
        },
        engine_factory=lambda url, **kw: _RecordingEngine(
            actual_db="wrong_live_database",
            owner_row=(valid_name, "tok-" + "a" * 28, "s1"),
            executed_sql=executed_sql,
        ),
    )
    handle = _fake_handle(valid_name)
    mgr._owned[valid_name] = handle

    with pytest.raises(UnsafeDatabaseError):
        mgr.verify_owned_database(db_url=handle.db_url, expected_handle=handle)
    with pytest.raises(UnsafeDatabaseError):
        mgr.drop_owned_database(handle)
    assert not any("DROP" in s.upper() for s in executed_sql)


def test_fails_closed_when_actual_connection_database_differs_from_expected() -> None:
    executed_sql: list[str] = []
    valid_name = generate_disposable_db_name()
    mgr = DisposableDatabaseManager(
        maintenance_url="postgresql+psycopg://127.0.0.1:5432/postgres",
        environment={},
        engine_factory=lambda url, **kw: _RecordingEngine(
            actual_db="libotix_dev",
            owner_row=(valid_name, "tok-" + "a" * 28, "s1"),
            executed_sql=executed_sql,
        ),
    )
    handle = _fake_handle(valid_name)
    mgr._owned[valid_name] = handle

    with pytest.raises(UnsafeDatabaseError):
        mgr.drop_owned_database(handle)
    assert not any("DROP" in s.upper() for s in executed_sql)


def test_fails_closed_when_identity_probe_unavailable() -> None:
    executed_sql: list[str] = []
    valid_name = generate_disposable_db_name()
    mgr = DisposableDatabaseManager(
        maintenance_url="postgresql+psycopg://127.0.0.1:5432/postgres",
        environment={},
        engine_factory=lambda url, **kw: _RecordingEngine(
            actual_db=valid_name,
            owner_row=None,
            executed_sql=executed_sql,
            raise_on_owner_query=True,
        ),
    )
    handle = _fake_handle(valid_name)
    mgr._owned[valid_name] = handle

    with pytest.raises(UnsafeDatabaseError):
        mgr.drop_owned_database(handle)
    assert not any("DROP" in s.upper() for s in executed_sql)


def test_real_postgres_disposable_db_lifecycle_and_failure_cleanup() -> None:
    mgr = DisposableDatabaseManager(environment=os.environ)
    if not mgr.can_connect_maintenance():
        pytest.skip("PostgreSQL 16 maintenance database unreachable")

    created_name: str | None = None
    # Seed a separate non-owned sentinel database check via pg_database read
    maint = mgr._engine_factory(mgr._maintenance_url, pool_pre_ping=True, future=True)
    try:
        with maint.connect() as conn:
            before_dbs = {
                row[0] for row in conn.execute(text("SELECT datname FROM pg_database")).fetchall()
            }

        with (
            pytest.raises(RuntimeError, match="simulated failure"),
            mgr.disposable_database() as owned,
        ):
            created_name = owned.db_name
            assert created_name not in before_dbs
            raise RuntimeError("simulated failure")

        assert created_name is not None
        with maint.connect() as conn:
            after_dbs = {
                row[0] for row in conn.execute(text("SELECT datname FROM pg_database")).fetchall()
            }
        assert created_name not in after_dbs
        assert before_dbs.issubset(after_dbs)
    finally:
        maint.dispose()
