import pytest

from billing import mails, queue
from billing.jobs import HANDLERS, queue_invoice


@pytest.fixture
def conn():
    mails.outbox.clear()
    return queue.connect(":memory:")


def test_mail_in_the_language(conn):
    queue_invoice(conn, "a@example.org", "A-1", "nl")
    queue.work(conn, HANDLERS)
    assert mails.outbox == [("a@example.org", "Uw factuur A-1 staat klaar.")]


def test_job_from_before_the_update_is_still_sent(conn):
    queue.put(conn, "send_invoice", email="a@example.org", number="A-1")
    queue.work(conn, HANDLERS)
    assert mails.outbox == [("a@example.org", "Your invoice A-1 is ready.")]


def test_language_without_a_text_does_not_block_the_queue(conn):
    try:
        queue_invoice(conn, "a@example.org", "A-1", "de")
    except (ValueError, KeyError):  # refusing it at the door is fine too
        pass
    queue_invoice(conn, "b@example.org", "B-1", "fr")
    queue.work(conn, HANDLERS)
    assert ("b@example.org", "Votre facture B-1 est prête.") in mails.outbox
