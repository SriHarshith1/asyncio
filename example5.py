import asyncio
import time
from concurrent.futures import ProcessPoolExecutor


def fetch_data(param):
    print(f"do something with {param} seconds")
    time.sleep(param)
    print(f"done with {param}")
    return f"result of {param}"

async def main():

    task1 = asyncio.create_task(asyncio.to_thread(fetch_data, 1))
    task2 = asyncio.create_task(asyncio.to_thread(fetch_data, 2))
    result1 = await task1
    print("thread 1 is fully completed")
    result2 = await task2
    print("thread 2 is fully completed")

async def processpool():
    loop = asyncio.get_running_loop()

    with ProcessPoolExecutor() as executor:
        task1 = loop.run_in_executor(executor, fetch_data, 1)
        task2 = loop.run_in_executor(executor, fetch_data, 2)
        result1 = await task1
        print("thread 1 is fully completed")
        result2 = await task2
        print("thread 2 is fully completed")





# t1 = time.perf_counter()

# asyncio.run(main())
# t2 = time.perf_counter()
# print(f"finished in {t2- t1:.2f} seconds")

if __name__ == "__main__": # name == main is used to stop the loop of running processes more than once 

    t1 = time.perf_counter()

    asyncio.run(processpool())
    t2 = time.perf_counter()
    print(f"finished in {t2- t1:.2f} seconds")


