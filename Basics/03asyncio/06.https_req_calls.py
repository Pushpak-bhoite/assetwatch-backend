import aiohttp
import requests
import rich
import asyncio
import httpx
print("======== Ex: 1 http call using request ===========")
def fetch_with_request():
    try:
        response = requests.get("https://jsonplaceholder.typicode.com/users", params={"page": 1}, timeout=10)
        response.raise_for_status()
        data = response.json()
        dm = list(map(lambda x: {"id": x["id"], "name":x["name"]}, data))
        rich.print(dm)
        return dm
    except Exception as e:
        print(e)
fetch_with_request()

print("======== Ex: 2 http call using async + httpx (2019) Mostly used ===========")
async def bring_data():
    async with httpx.AsyncClient() as client: 
        response = await client.get("https://jsonplaceholder.typicode.com/users", params={"page":1})
        print("status-code --->", response.status_code)
        rich.print(list(map(lambda x: x["id"],response.json())))
        
asyncio.run(bring_data())

print("======== Ex: 3 http call using async + aiohttp (2014) ===========")

async def fetch_with_aiohttp():
    async with aiohttp.ClientSession() as client: 
        
        res = await client.get("https://jsonplaceholder.typicode.com/users", params={"page": 1})
        data = await res.json() #**** we need to use await before json() if we r usinf aiohttp
        rich.print(list(map(lambda x: x["id"], data)))
        
asyncio.run(fetch_with_aiohttp())





# raise_for_status
# 200–399 (success or redirect)	Does nothing
# 400–499 (client error: 404, 401, ...)	Raises HTTPError("404 Client Error: Not Found for url: ...")
# 500–599 (server error: 500, 503, ...)	Raises HTTPError("500 Server Error: ...")
