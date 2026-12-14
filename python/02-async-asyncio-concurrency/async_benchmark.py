"""Python AsyncIO concurrency demo comparing sequential I/O vs asyncio.gather()."""
from __future__ import annotations

import asyncio
import time


async def fetch_service_mock(name: str, delay_sec: float = 0.05) -> dict[str, str]:
    await asyncio.sleep(delay_sec)
    return {"service": name, "status": "ok"}


async def run_sequential(names: list[str], delay_sec: float = 0.05) -> list[dict[str, str]]:
    results = []
    for name in names:
        results.append(await fetch_service_mock(name, delay_sec))
    return results


async def run_concurrent(names: list[str], delay_sec: float = 0.05) -> list[dict[str, str]]:
    tasks = [fetch_service_mock(name, delay_sec) for name in names]
    return list(await asyncio.gather(*tasks))


async def run_bounded(names: list[str], limit: int = 3, delay_sec: float = 0.05) -> list[dict[str, str]]:
    sem = asyncio.Semaphore(limit)

    async def _guarded(name: str) -> dict[str, str]:
        async with sem:
            return await fetch_service_mock(name, delay_sec)

    return list(await asyncio.gather(*[_guarded(n) for n in names]))


if __name__ == "__main__":
    services = [f"svc-{i}" for i in range(6)]
    t0 = time.perf_counter()
    asyncio.run(run_sequential(services, 0.04))
    seq_ms = (time.perf_counter() - t0) * 1000.0

    t1 = time.perf_counter()
    asyncio.run(run_concurrent(services, 0.04))
    conc_ms = (time.perf_counter() - t1) * 1000.0
    print(f"Sequential 6x I/O: {seq_ms:.1f}ms | Concurrent gather: {conc_ms:.1f}ms")
