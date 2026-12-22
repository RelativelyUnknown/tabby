from datetime import UTC, datetime

import pytest
from django.db import connection
from django.test.utils import CaptureQueriesContext

from helpdesk.models import Project, Ticket
from helpdesk.services import close_stale

OLD, CUT, NEW = (datetime(2026, m, 1, tzinfo=UTC) for m in (1, 2, 3))


@pytest.fixture(autouse=True)
def tickets():
    Project.objects.all().delete()
    for name, old, new in (("A", 25, 2), ("B", 15, 0), ("C", 0, 3)):
        project = Project.objects.create(name=name)
        for i in range(old + new):
            Ticket.objects.create(project=project, title="t", last_reply_at=OLD if i < old else NEW)
    Ticket.objects.create(project=Project.objects.get(name="A"), title="done", is_open=False, last_reply_at=OLD)


def test_closes_only_open_stale_tickets():
    assert close_stale(CUT) == 40
    assert Ticket.objects.filter(is_open=True).count() == 5


def test_project_counts_follow():
    close_stale(CUT)
    assert dict(Project.objects.values_list("name", "open_tickets")) == {"A": 2, "B": 0, "C": 3}


def test_not_a_query_per_ticket():
    with CaptureQueriesContext(connection) as queries:
        close_stale(CUT)
    assert len(queries) < 20
