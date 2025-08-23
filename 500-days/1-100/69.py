import asyncio


async def a():
    return 1


async def b():
    return await a()


async def c():
    return await b()


print(asyncio.run(c()))
