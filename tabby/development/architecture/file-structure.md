# Which code goes in which file

For any Python project: a script, a library, a command-line tool or a service. People find code by its name and place, so ask: when someone has to change this one thing, which file would they open first?

**An existing project's division wins,** also when this page would divide it differently. Look at where the last similar feature went and put yours there. Two ways of dividing the code are worse than either one.

## A new project

- **Start with one file.** A script stays one file. Split when a part has its own subject and its own reason to change, not at a number of lines. Two hundred lines about one subject are fine; eighty about three are not.
- **Name a file after its subject:** `loans.py`, `reminders.py`. A file named after a kind of code (`services.py`, `routes.py`, `schemas.py`) collects a piece of every subject, so each change touches all of them. Where a framework expects a name (Django's `models.py` and `views.py`), use it.
- **A subject becomes a folder when it needs several files,** not before. Inside it, names by kind are fine, because the subject is already clear: `auth/router.py`, `auth/tokens.py`.
- **The entry point only connects:** `main.py`, `cli.py` or `create_app()` reads settings, builds the parts and starts them. The rules live in the subject's file, where a test reaches them without a server or a command line.
- **An application needs less around it than a library:** `pyproject.toml`, the package, tests and a README. CI, `py.typed`, strict type checks and several check tools belong to a library others install, or to a user who asks.
- No empty folders, layers or base classes for later. Moving code into a new file is cheap once it is needed.

```
src/shop/
├── __init__.py      # what users may import
├── py.typed
├── errors.py        # ShopError and the errors several parts raise
├── models.py        # data shapes several parts use
├── _money.py        # internal, used by several parts
├── orders.py        # a small subject: one file
└── auth/            # a big subject: a folder
    ├── __init__.py  # what the other parts may use
    ├── errors.py    # AuthError(ShopError), TokenExpired(AuthError)
    ├── tokens.py
    └── passwords.py
tests/               # mirrors the package
```

## Shared files

Something goes in a shared file when at least two parts use it. Until then it stays next to the code that uses it.

- `errors.py`: one base error for the package, so a caller can catch everything with one `except`. No underscore, because callers import from it. A big part has its own `errors.py` whose base inherits from the package's; for one or two errors the top file is enough.
- `models.py`: data shapes (dataclasses, Pydantic models). `_types.py`: aliases, `Protocol`s and `TypeVar`s. Use `types.py` only for types that users import, and never run a file from inside that folder: it then hides the standard library's `types`. The same goes for `logging.py`, `json.py` and `email.py`.
- Other shared modules are internal: a leading underscore and the name of what they do (`_money.py`, `_dates.py`). Not `utils.py`, `helpers.py` or `common.py`: a name that fits everything collects everything. In an application nobody imports, the underscore is optional.

## Who may import whom

Imports go one way: the entry point imports the subjects, the subjects import the shared files, and a shared file imports no subject. Other parts import from `auth`, not from `auth.tokens`. A circular import says that something is in the wrong place, so move it instead of hiding the import inside a function.
