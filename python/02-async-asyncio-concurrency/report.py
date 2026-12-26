import asyncio
import time


def old_report():
    time.sleep(1)
    return "Report ready"


async def main():
    job = asyncio.to_thread(old_report)
    print(await job)


asyncio.run(main())
