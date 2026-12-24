# Persistence: SQLAlchemy 2.x, SQLModel, Alembic

## Models

```python
from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

class Base(DeclarativeBase):
    pass

class Order(Base):
    __tablename__ = "orders"

    id: Mapped[int] = mapped_column(primary_key=True)
    owner_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)
    status: Mapped[str] = mapped_column(String(20))
    lines: Mapped[list["OrderLine"]] = relationship(back_populates="order")
```

- 2.x style only: `Mapped[...]` and `mapped_column`, `select()` statements, `session.execute(...)`/`session.scalars(...)`. No legacy `session.query(...)` in new code.
- Constraints in the schema (`nullable=False`, unique constraints, foreign keys, check constraints), not only in Pydantic.

## Sessions

```python
engine = create_async_engine(settings.database_url, pool_pre_ping=True)
SessionLocal = async_sessionmaker(engine, expire_on_commit=False)

async def get_session() -> AsyncIterator[AsyncSession]:
    async with SessionLocal() as session:
        yield session
```

- One engine per process, created at import or in the lifespan; one session per request through a dependency.
- The service decides the transaction boundary: `async with session.begin():` around a unit of work, or an explicit `commit()`.
- `expire_on_commit=False` for async sessions, so attributes stay readable after commit.
- Async code never triggers lazy loading; load relationships explicitly with `selectinload`/`joinedload` in the query.
- Use an async driver with async sessions (`asyncpg`, `psycopg` 3 async, `aiosqlite`); a sync driver blocks the event loop.

## Queries

- Filter by owner or tenant in the query itself (`select(Order).where(Order.id == order_id, Order.owner_id == user_id)`).
- Paginate with keyset pagination (`WHERE id > :last_id ORDER BY id LIMIT :n`) for large tables; offset pagination degrades with depth.
- Batch inserts and updates with `insert(...).values([...])` or `session.add_all`; no per-row commits.
- "Is it taken?" followed by an insert is two steps, and two requests can both pass the first. The unique constraint decides; the earlier check only gives a nicer message. Catch `IntegrityError` around the write, turn the constraint you expected into the caller's error, and re-raise any other. Do it inside a savepoint (`session.begin_nested()`, a nested `transaction.atomic()` in Django), because a failed statement otherwise spoils the whole transaction and the next query raises `PendingRollbackError` or `TransactionManagementError`.
- A rule over several rows (at most three projects, enough seats left) has no unique constraint to catch it (overlapping ranges do: PostgreSQL's `EXCLUDE`): two requests count two, and both insert. Under the default isolation level the check needs a lock that every writer takes, held until commit: lock the parent row, then count (`SELECT ... FOR NO KEY UPDATE`; in Django `select_for_update(no_key=True)`), or take an advisory lock for that rule. Prove it with two real connections; SQLite and a single-connection test cannot show the race.
- Read, change, save writes back what you read. Two editors who change different fields of one row overwrite each other when the save writes every column. Write only the changed fields, let the database do arithmetic (`hits = hits + 1`), and where a person edits a form, carry a version and update `WHERE id = :id AND version = :version`; zero rows changed means someone else was first.
- PostgreSQL: lock first, join second. A `SELECT ... JOIN ... FOR UPDATE` that had to wait re-checks only the locked row, so if the foreign key changed meanwhile it returns no row at all, although both rows exist. Lock the one row (its own query, or a `MATERIALIZED` CTE), then read the related ones. In Django, `select_related(...).select_for_update()` also locks the related rows unless you pass `of=("self",)`.
- Get-or-create: `INSERT ... ON CONFLICT DO NOTHING RETURNING id` returns nothing for a row that already exists, and a `UNION` with a `SELECT` in the same statement can return nothing when another transaction has just committed it. Insert, then select in a second statement.
- A function on an indexed column hides the index (`ts::date = :day`, Django's `ts__date=day`, `lower(email)`). Compare the bare column with a half-open range (`ts >= :start AND ts < :end`, both in the user's zone), or index the expression.
- A filter across a one-to-many join repeats the parent once per match, which also inflates counts and sums. Ask with `EXISTS` instead of adding `DISTINCT` afterwards.
- An id is not a creation time. UUIDv7 sorts roughly by time, which is good for indexes, but order across processes is not guaranteed and the embedded time can drift from the clock (after a one-hour step back, Python 3.14 kept issuing ids an hour ahead). Store `created_at`, order by `(created_at, id)`, and remember the id shows its holder roughly when the row was made.
- Never build SQL with f-strings; use bound parameters (`text("... WHERE id = :id")`, `.params(id=...)`).

## SQLModel

SQLModel combines a SQLAlchemy model and a Pydantic model in one class. Keep table models (`table=True`) separate from API input and output models, or the API exposes every column.

## Migrations (Alembic)

- Every schema change ships a migration generated with `alembic revision --autogenerate -m "..."` and then read: autogenerate misses renames (it sees drop plus add), some type changes, server defaults and constraints on some backends.
- Never edit a migration that has run in a shared environment; add a new one.
- Run migrations as a separate deployment step (a job or init container), not on application startup, where several workers race.
- A schema change that waits for its lock also blocks every query that arrives after it, plain reads included, so one long transaction plus a "fast" `ALTER TABLE` stops the service. Set `lock_timeout` (a few seconds) for migrations and retry, and build indexes on live tables with `CREATE INDEX CONCURRENTLY`, outside a transaction.
- Zero-downtime changes go in phases: add a nullable column and deploy code that writes both; backfill; switch reads; drop the old column later.
- Test migrations: upgrade from an empty database to head in CI, and `alembic check` (Alembic 1.9+) to catch models without migrations.
