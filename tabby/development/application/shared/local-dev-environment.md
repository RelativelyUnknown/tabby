# Local development environment

The goal: a new clone runs the app and its tests with two commands, and the setup matches what runs in CI and in production closely enough that "works on my machine" means something.

- **Two commands.** `uv sync` (or the project's install) and `make run` or `make test`, written in the README's first section. If it needs more, the README says what and why.
- **Services in Docker Compose.** Run the database, cache and queue from `compose.yaml`, not installed on the host: the same engine and major version as production, a named volume for data, and a `healthcheck` so `depends_on: condition: service_healthy` waits for the database. Run the app itself on the host for fast reloads, or in Compose with the source mounted; do not do both.
- **Configuration.** A committed `.env.example` lists every variable with a harmless value and a comment; `.env` is in `.gitignore`. The app fails at start-up with the name of any missing variable. Never a copy of production data and never a production secret on a laptop.
- **Seed data.** A command (`make seed`) creates made-up records so the app is usable at once. Fixtures for tests are separate, small and built in the test.
- **Same checks as CI.** Install the pre-commit hook only for what CI also runs (formatter, linter), so a commit that passes locally passes in CI. Slow checks (types, tests) run in `make check`, not in the hook.
- **One Python.** The project pins its Python in `.python-version` or `requires-python`; the container, CI and the laptop use the same minor.
- **Tests do not touch the dev database.** They use a throwaway database created per run (a container, or a schema per test worker), reset by the fixtures.
- **Dev containers and editors.** A `.devcontainer` is optional. Add it only when the setup needs system packages that are hard to install by hand, and keep it a thin wrapper around the same commands.
- **When it breaks.** A teammate's "it doesn't start" is a bug in the README or the compose file: fix those, not the person's machine.
