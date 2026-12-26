import asyncio


async def make_coffee():
    print("Start the coffee")
    await asyncio.sleep(1)
    print("Coffee is ready")


asyncio.run(make_coffee())
