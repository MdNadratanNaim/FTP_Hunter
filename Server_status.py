import sys
import runpy
import asyncio
import aiohttp
from os import path

active_servers = []
# Get base path
if getattr(sys, 'frozen', False):
    base_path = sys._MEIPASS
else:
    base_path = path.dirname(path.abspath(__file__))


# Define an asynchronous function to check if a server is active
async def is_server_active(session, server):
    try:
        # Try to connect to the server
        async with session.get(server) as response:
            active_servers.append(server)
            print(server)
            # Return server address and True if the server is active
            return server, True
    except:
        # Return server address and False if the server is not active
        return server, False


async def main(servers):
    # 60 seconds timeout
    timeout = aiohttp.ClientTimeout(total=60)
    # Create a ClientSession object which will hold the TCP connection pool
    async with aiohttp.ClientSession(timeout=timeout) as session:
        # Use the event loop to run the is_server_active function on each server concurrently
        tasks = [is_server_active(session, server) for server in servers]
        results = await asyncio.gather(*tasks)

    # Results
    # for server_address, result in results:
        # print(f"Server {server_address} is {'active' if result else 'not active'}")


# Create an asyncio event loop
loop = asyncio.get_event_loop()

# Load server list and call main
server_list = []
file_list = ['tv_data.txt', 'ftp_data.txt', 'international_data.txt']
for file in file_list:
    with open(path.join(base_path, 'All_servers', file), 'r') as f:
        server_list.append(f.read().split('\n'))

# Run server status
for i in range(3):
    loop.run_until_complete(main(server_list[i]))
    with open(path.join(base_path, 'Active_servers', file_list[i]), 'w') as f:
        f.write('\n'.join(active_servers))
    active_servers = []

# Create html file
runpy.run_path(path.join(base_path, 'Create_html.py'))
