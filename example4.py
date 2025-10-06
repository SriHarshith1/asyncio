import asyncio
import time

async def fetch_data(param):
    print(f"do something with {param} seconds")
    await asyncio.sleep(param) # time.sleep is used in instead of asyncio.sleep it's gonna be a synchronous progam
    print(f"done with {param}")
    return f"result of {param}"

async def main():
    task1 = asyncio.create_task(fetch_data(1))
    task2 = asyncio.create_task(fetch_data(2))
    result1 = await task2
    print("task1 is fully completed")
    result2 = await task1
    print("task2 is fully completed")
    return [result1, result2]

t1 = time.perf_counter()

asyncio.run(main())
t2 = time.perf_counter()
print(f"finished in {t2- t1:.2f} seconds")



