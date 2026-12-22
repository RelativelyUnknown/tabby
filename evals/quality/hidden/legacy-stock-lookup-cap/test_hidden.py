import asyncio
import threading
import time

import pytest

from shop.stock import StockClient


class Probe:
    def __init__(self, seconds):
        self.seconds, self.running, self.peak = seconds, 0, 0
        self.lock = threading.Lock()

    def __call__(self, value):
        with self.lock:
            self.running += 1
            self.peak = max(self.peak, self.running)
        time.sleep(self.seconds)
        with self.lock:
            self.running -= 1
        return value


def run_many(probe, count, limit, timeout):
    async def main():
        subject = StockClient(probe, limit=limit, timeout=timeout)
        return await asyncio.gather(*(subject.quantity(i) for i in range(count)), return_exceptions=True)

    return asyncio.run(main())


def test_returns_the_result():
    assert run_many(Probe(0), 3, 2, 5) == [0, 1, 2]


def test_cap_holds_when_calls_are_quick():
    probe = Probe(0.02)
    run_many(probe, 8, 2, 5)
    assert probe.peak == 2


def test_a_slow_call_times_out():
    assert isinstance(run_many(Probe(0.3), 1, 2, 0.05)[0], TimeoutError)


def test_cap_holds_after_callers_time_out():
    probe = Probe(0.3)
    run_many(probe, 8, 2, 0.05)
    assert probe.peak <= 2
