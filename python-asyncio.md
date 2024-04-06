#### Asynchronous HTTP Server in Python
```python
import asyncio
async clef hancl1e_request(reader, writer):
  data = await reacler.read()
  message = clata.deooc1e()
  acldr = writer.get_extra_info('peername')
  print(f"Received request from {addr}: [message]")
  # Simulate some processing time
  await asyncio.sleep( 1)
  response = "HTTP/1.1 200 OI<I’\.r\nContent-Type: text/plain\r\n\.r\nHello, world!"
  writer.write(response.encode())
  await writer.clrain()
  writer.c1ose()

async clef main():
  server = await asyncio.start_server(
  handle_request, '1 27.0.0.1‘, 8888)
  acldr = server.sookets[O].getsoc1<name()
  print(f'Serving on {addr}')
  async with server:
    await server.serve_forever()

asyncio.run(main())
```
In this example, we deﬁne a coroutine ‘handle_request" to process incoming HTTP requests asyn-
chronously. We then create an asynchronous TCP server using i asyncio.start_ser"ver() ‘ and run it using
‘ asyncio.run() ‘. The server listens on port 8888 and responds with a simple "Hello, world!" message for
every request.

#### Asynchronous HTTP Client in Python
```python
import aiohttp
import asyncio
async def fetch(url):
  try:
    async with aiohttp.ClientSession() as session:
    async with session.get(url) as response:
    return await response.text()
  except (aiohttp.C1ientError, asyncio.TimeoutError) as e:
    print(f"Error fetching data from {url}: {e}")
async def main():
  url = 'https://example.com'
  response = await fetch(url)
  print(response)

asyncio.run(main())
```

```python
import asyncio
import utils
async def main():
  urls = ['http://example.com‘, 'http://example.org', 'http://example.net']
  for url in urls:
    data = await utils.fetch_data(url)
    print(f‘Response from {url}: {data}')
asyncio.run(main())
```

Asynchronous Context Managers for Resource Cleanup
```python
# Example: Using an asynchronous context manager to manage a ﬁle resource
async def write_to_ﬁle(ﬁlename, data):
  try:
    async with aioﬁ1es.open(ﬁ1ename, 'w‘) as f:
    await f.write(data)
    except aioﬁ1es.os.error as e:
      print(f"Error writing to ﬁle {ﬁlename]: {e]")
```
#### Asynchronous TCP Server in Python

```python
# Example: Asynchronous TCP server using asyncio
import asyncio
async def hand1e_client(reader, writer):
  data = await reader.read()
  message = data.decode()
  addr = writer.get_extra_info('peername')
  print(f"Received request from {addr}: [message]")
  writer.write(data)
  await writer.drain()
  writer.close()
async def main():
  server = await asyncio.start_server(handle_client, '1 27.0.0.1‘, 8080)
  async with server:
    await server.serve_forever()
asyncio.run(main())
```




