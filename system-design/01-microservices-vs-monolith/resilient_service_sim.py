"""Circuit breaker simulation comparing unguarded cascading failure vs protected calls."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Callable


@dataclass
class CircuitBreaker:
    failure_threshold: int = 3
    recovery_timeout_ticks: int = 2
    state: str = "CLOSED"
    failure_count: int = 0
    opened_at_tick: int = 0

    def call(self, tick: int, fn: Callable[[], str]) -> str:
        if self.state == "OPEN":
            if tick - self.opened_at_tick >= self.recovery_timeout_ticks:
                self.state = "HALF_OPEN"
            else:
                return "FALLBACK_FAST_FAIL"

        try:
            result = fn()
        except RuntimeError:
            self.failure_count += 1
            if self.failure_count >= self.failure_threshold or self.state == "HALF_OPEN":
                self.state = "OPEN"
                self.opened_at_tick = tick
            return "UPSTREAM_ERROR"

        self.failure_count = 0
        self.state = "CLOSED"
        return result


if __name__ == "__main__":
    cb = CircuitBreaker(failure_threshold=2, recovery_timeout_ticks=2)
    responses = [False, False, False, False, True, True]
    for tick, healthy in enumerate(responses):
        def downstream(ok=healthy):
            if not ok:
                raise RuntimeError("timeout")
            return "OK"

        outcome = cb.call(tick, downstream)
        print(f"tick={tick} healthy={healthy} outcome={outcome} state={cb.state}")
