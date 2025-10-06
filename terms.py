import asyncio 
import time


def sync_function(test_param):
    print("this is a synchronus function")

    time.sleep(0.1)

    return f"sync result:  {test_param}"


async def async_function(test_param):
    print("this is an asynchronous function")

    await asyncio.sleep(0.1)

    return f"async result: {test_param}"

async def main():
    # sync_result = sync_function("test")
    # print(sync_result)

    # -- futures
    # loop = asyncio.get_running_loop()
    # future = loop.create_future()
    # print(f"Empty future : {future}")

    # future.set_result("future result: test ")
    # future_result = await future
    # print(future_result)

    # -- coroutines 

    # coroutine_obj = async_function("test")
    # print(coroutine_obj)

    # coroutine_result = await coroutine_obj
    # print(coroutine_result)


    # -- tasks
    task1 = asyncio.create_task(async_function("test1"))
    print(task1)

    task1_result = await task1
    print(task1_result)



#starting the event loop with asyncio.
if __name__ == "__main__":
    asyncio.run(main())