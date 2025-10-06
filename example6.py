import asyncio
import time


# running numeral tasks at a same time. you can pass in coroutines or tasks to gather
async def factorical(name, number):
    f =1 
    for i in range(2, number + 1):
        print(f"task {name} : compute  factorical ({number}, currently at i = {i} ..")
        await asyncio.sleep(1)
        f = f*i
    print(f"task {name}: factorial({number}) = {f}")
    return f

async def main():
    #schedule three cells concurreently
    l = await asyncio.gather(
        factorical("a", 2),
        factorical("b", 3),
        factorical("c", 4)
    )
    print(l)

asyncio.run(main())


