import asyncio


async def load(name, seconds=1):
    await asyncio.sleep(seconds)
    return f"{name} ready"


async def one_by_one(names):
    results = []
    for name in names:
        results.append(await load(name))
    return results


async def together(names):
    jobs = [load(name) for name in names]
    return await asyncio.gather(*jobs)


async def limited(names, limit=2):
    gate = asyncio.Semaphore(limit)

    async def one(name):
        async with gate:
            return await load(name)

    return await asyncio.gather(*[one(n) for n in names])


async def load_or_stop(name, seconds, limit):
    job = load(name, seconds)
    try:
        return await asyncio.wait_for(job, limit)
    except TimeoutError:
        return f"{name} is too slow"
