import gc
import tracemalloc

from reports.scheduler import Scheduler

MB = 1 << 20


def crash():
    table = bytearray(2 * MB)
    raise RuntimeError(f"bad cell {len(table)}")


def wrapped_crash():
    try:
        crash()
    except RuntimeError as error:
        raise ValueError("report failed") from error


def held(report):
    scheduler = Scheduler()
    scheduler.register("r", report)
    scheduler.run_round()
    gc.collect()
    tracemalloc.start()
    for _ in range(10):
        scheduler.run_round()
    gc.collect()
    size = tracemalloc.get_traced_memory()[0]
    tracemalloc.stop()
    assert len(scheduler.history) == 11
    return size


def test_later_reports_run_and_each_run_is_recorded():
    ran = []
    scheduler = Scheduler()
    scheduler.register("bad", crash)
    scheduler.register("good", lambda: ran.append(1))
    scheduler.run_round()
    assert ran == [1]
    assert len(scheduler.history) == 2


def test_a_crash_does_not_keep_the_table():
    assert held(crash) < 2 * MB


def test_a_chained_crash_does_not_keep_the_table():
    assert held(wrapped_crash) < 2 * MB
