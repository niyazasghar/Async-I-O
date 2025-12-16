import asyncio
import time

async def task(name, seconds):
    print(f"{name} started")
    await asyncio.sleep(seconds)   # non-blocking wait
    print(f"{name} finished after {seconds}s")

async def main():
    start = time.perf_counter()

    # Run both tasks "at the same time"
    await asyncio.gather(
        task("A", 2),
        task("B", 2),
    )

    elapsed = time.perf_counter() - start
    print(f"Total time: {elapsed:.2f}s")

asyncio.run(main())
