# CI, deploys and environments

For a typical Python service or tool: what the pipeline runs, how a change reaches production, and how to undo it. `dependencies/uv-workflows-ci-docker.md` has the uv and Docker mechanics, `deployment-and-containers.md` the server and image, `database-and-migrations.md` the schema side.

## The pipeline

- One command runs the project's checks locally and in CI (`make check` or the project's equivalent: formatter check, linter, type checker, tests). CI calls that command, so a green local run means a green pipeline, and nobody edits two places to change a check.
- Jobs in order of cost: lint and types first (seconds), tests across the supported Python versions, then build the image, then a dependency audit (`uv lock --check`, then the project's audit tool). A failing cheap job stops the dear ones.
- Test the oldest and the newest supported Python (`requires-python` and the latest release), not every minor in between. `fail-fast: false` on the matrix, so one failure does not hide another.
- Cache the package manager's cache keyed on the lock file; never cache the virtual environment across lock changes.
- Least privilege: `permissions: contents: read` at the top, widen per job only where needed. Secrets reach only the jobs that need them, never pull-request jobs from forks. Pin third-party actions to a tag or a commit SHA.
- A flaky job is a bug in the test (`testing/flaky-tests.md`), not a reason to add a retry step to the workflow.

## One artifact, promoted

- Build the image once per commit and tag it with the commit SHA. Staging and production run that same image; only the configuration differs. Never rebuild for production, and never deploy `latest`.
- Configuration comes from the environment (`application/shared/settings-and-secrets.md`). No `if env == "prod"` branches in code: a branch that runs only in production is code that was never tested.
- Keep staging close to production in what matters (same image, same database engine and major version, same migration path), and cheap where it does not (one replica, a small instance).
- After a deploy, a smoke test calls the readiness endpoint and one real read path. A deploy whose smoke test fails rolls back by itself, or stops and says so.

## Migrations and rollbacks

- Schema changes run before the new code takes traffic, so the old and the new code must both work against the new schema. Do it in steps: add the column or table (nullable or with a default), deploy code that writes both, backfill, switch reads, then drop the old one in a later release.
- Never rename or drop a column in the same release that stops using it.
- Rolling back means deploying the previous image. Migrations are forward-only in production: a rollback that needs a down-migration was not a safe change. Say which step is irreversible in the change description (a drop, a data rewrite) and take a backup before it.
- A new behaviour that is risky goes behind a setting (an environment variable or a row in a table), off by default, turned on after the deploy. Delete the setting once the behaviour is the only one, or it becomes a permanent branch.

## Scheduled and background work

- A scheduled job is a command the image already knows (`python -m pkg.jobs.cleanup`), run by the platform's scheduler (cron, a Kubernetes CronJob, a cloud scheduler). It is idempotent, has a timeout and logs a start, an outcome and a duration, because nobody is watching it.
- One scheduler, one place for the schedule. A cron line on one server that nobody remembers is an outage waiting.

## Infrastructure as code

- Use it when there is more than one environment or more than one person who must reproduce it; keep the first version small (the service, its database, its secrets and its scheduler), in the repository or one next to it.
- Do not write Terraform, Helm or Kubernetes manifests for a project that deploys to a platform that does it from a short file (a PaaS, Cloud Run, a single VM with Docker Compose). The simplest thing that reproduces the setup is the right size.
- Plan before apply, read the plan, and never put secrets in state or in the repository.

## Before shipping a change that touches production

State in the change description: what is deployed, what the smoke test is, how to roll back, which step cannot be undone, and who is told. If any answer is "I don't know", the change is not ready.
