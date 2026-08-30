"""SQLite-backed storage for commitments."""

from __future__ import annotations

import sqlite3
from datetime import date

from beforehand import config
from beforehand.schema import Commitment, StoredCommitment

_SCHEMA = """
CREATE TABLE IF NOT EXISTS commitments (
    id TEXT PRIMARY KEY,
    owner TEXT NOT NULL,
    source_document TEXT NOT NULL,
    created_at TEXT NOT NULL,
    status TEXT NOT NULL,
    commitment_json TEXT NOT NULL
);
"""


def connect(db_path: str | None = None) -> sqlite3.Connection:
    conn = sqlite3.connect(db_path or config.DB_PATH)
    conn.execute(_SCHEMA)
    return conn


def save(
    conn: sqlite3.Connection,
    owner: str,
    source_document: str,
    commitments: list[Commitment],
) -> list[StoredCommitment]:
    stored = [
        StoredCommitment(owner=owner, source_document=source_document, commitment=c)
        for c in commitments
    ]
    conn.executemany(
        "INSERT INTO commitments "
        "(id, owner, source_document, created_at, status, commitment_json) "
        "VALUES (?, ?, ?, ?, ?, ?)",
        [
            (
                s.id,
                s.owner,
                s.source_document,
                s.created_at.isoformat(),
                s.status,
                s.commitment.model_dump_json(),
            )
            for s in stored
        ],
    )
    conn.commit()
    return stored


def _row_to_stored(row: tuple) -> StoredCommitment:
    id_, owner, source_document, created_at, status, commitment_json = row
    return StoredCommitment(
        id=id_,
        owner=owner,
        source_document=source_document,
        created_at=created_at,
        status=status,
        commitment=Commitment.model_validate_json(commitment_json),
    )


def all(conn: sqlite3.Connection) -> list[StoredCommitment]:
    rows = conn.execute(
        "SELECT id, owner, source_document, created_at, status, commitment_json "
        "FROM commitments ORDER BY created_at"
    ).fetchall()
    return [_row_to_stored(row) for row in rows]


def due(conn: sqlite3.Connection, today: date, horizon_days: int) -> list[StoredCommitment]:
    rows = conn.execute(
        "SELECT id, owner, source_document, created_at, status, commitment_json "
        "FROM commitments WHERE status = 'open'"
    ).fetchall()
    return [
        stored
        for stored in (_row_to_stored(row) for row in rows)
        if stored.is_due(today, horizon_days)
    ]
