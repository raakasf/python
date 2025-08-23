import asyncio


async def f(x):
    return x * 2


async def main():
    r = await asyncio.gather(f(2), f(3))
    print(r)


asyncio.run(main())
