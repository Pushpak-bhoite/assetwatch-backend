import httpx 
import asyncio

import rich
async def bring_data1():
  async with httpx.AsyncClient() as client: 
    res = await client.get("https://jsonplaceholder.typicode.com/users", params={"page": 1})
    return [ {x["id"]: x["name"]} for x in res.json() if x["id"] % 2== 0]

async def collect_tasks():
    
    tasks = await asyncio.gather(bring_data1(), bring_data1(), return_exceptions=True)
    # rich.print("t1-->", t1)
    for i, data in enumerate(tasks):
        rich.print(i, data)
    
# T1 =  asyncio.gather(bring_data1())
asyncio.run(collect_tasks())