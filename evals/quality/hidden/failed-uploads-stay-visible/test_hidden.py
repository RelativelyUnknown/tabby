import gc
import tracemalloc

from ingest.worker import Worker

MB = 1 << 20


def bad(kind, size=2 * MB):
    body = b"x" * size
    return b'{"a": "' + body + (b'"}' if kind == "shape" else b'" oops')


def held(kind):
    worker = Worker()
    worker.run([("warm.json", bad(kind, 10))])
    gc.collect()
    tracemalloc.start()
    worker.run((f"u{i}.json", bad(kind)) for i in range(10))
    gc.collect()
    size = tracemalloc.get_traced_memory()[0]
    tracemalloc.stop()
    assert len(worker.failures) == 11
    return size


def test_good_uploads_after_a_bad_one_are_imported():
    worker = Worker()
    worker.run([("bad.json", b"nope"), ("ok.json", b'[{"id": 1}]')])
    assert worker.imported == 1
    assert len(worker.failures) == 1


def test_a_wrong_shape_does_not_keep_the_payload():
    assert held("shape") < 2 * MB


def test_a_parse_error_does_not_keep_the_payload():
    assert held("syntax") < 2 * MB
