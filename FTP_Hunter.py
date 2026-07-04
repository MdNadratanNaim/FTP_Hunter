import sys
import aiohttp
import asyncio
import webbrowser
from os import path
from tkinter import Tk, Button, messagebox, Label, font
try:
    from ctypes import windll
    windll.shcore.SetProcessDpiAwareness(1)
except:
    pass

# Get base path
if getattr(sys, 'frozen', False):
    base_path = sys._MEIPASS
else:
    base_path = path.dirname(path.abspath(__file__))


root = Tk()
root.config(bg='#222222')
root.title('Setup')
Label(root, text='Naim', fg='#FFFFFF', bg='#222222', font=('Courier', 100), anchor='se').pack(padx=10, pady=10)
window_w, display_w, scale_refactor, display_refactor, display_h = 0, 0, 0, 0, 0


def scale():
    global display_w, window_w, scale_refactor, display_refactor, display_h
    # Base = 344 x 158
    window_w = root.winfo_width()
    # Base = 1920 x 1080
    display_w = root.winfo_screenwidth()

    scale_refactor = int((344 / window_w) * (display_w / 1920))
    display_refactor = int(display_w / 1920)

    # Destroy after completion
    root.destroy()


root.after(1000, scale)
root.mainloop()


def run_server_status(path_=base_path):
    update_button['state'], open_button['state'] = 'disabled', 'disabled'
    wait_message = Label(root, text='Wait, Updating...', fg='blue', font=font1, width=19, height=2)
    wait_message.pack(padx=20, pady=20)
    root.update()

    active_servers = []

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
        timeout = aiohttp.ClientTimeout(total=15)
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
        with open(path.join(path_, 'All_servers', file), 'r') as f:
            server_list.append(f.read().split('\n'))

    # Run server status
    for i in range(3):
        loop.run_until_complete(main(server_list[i]))
        with open(path.join(path_, 'Active_servers', file_list[i]), 'w') as f:
            f.write('\n'.join(active_servers))
        active_servers = []

    # Create html file
    file_list = ['tv_data.txt', 'ftp_data.txt', 'international_data.txt']
    server_list = []
    for file in file_list:
        with open(path.join(base_path, 'Active_servers', file), 'r') as f:
            server_list.append(f.read().split('\n'))

    # Write html file
    start = """
    <!DOCTYPE html>
    <html>
    <head>
    <title>
    Active Server list By FTP Hunter
    </title>
    <style>
    .h1others {
      text-align: center;
      font-size: 400%;
      color: green;
      font-family: Courier, sans-serif;
    }
    .h1alart {
      text-align: center;
      font-size: 400%;
      color: red;
      font-family: Courier, sans-serif;
    }
    a {
      display: block;
      text-align: center;
      font-size: 200%;
      text-decoration: none;
      font-family: Courier, sans-serif;
    }
    a:active {
      color: red;
    }
    </style>
    </head>
    <body>
    <h1 class="h1alart">Note: Some of the servers might not work properly or might appear in wrong category</h1>
    <br><br>
    """
    end = """
    </body>
    </html>
    """

    header_list = ['TV Servers: ', 'FTP Servers: ', 'INTERNATIONAL Servers: ']
    with open(path.join(base_path, 'Active_servers', 'Active_servers_by_FTP_Hunter.html'), 'w') as f:
        f.write(start)
        for servers, header in zip(server_list, header_list):
            f.write(f'<h1 class="h1others">{header}</h1>\n')
            [f.write(f'<a href="{i}" target="_blank">{i}</a><br>\n') for i in servers]
            f.write('<br><br><br><br>')
        f.write(end)


    wait_message.destroy()
    messagebox.showinfo("Success", "Server list has been updated")
    update_button['state'], open_button['state'] = 'normal', 'normal'


def show_servers():
    file_path = path.join(base_path, 'Active_servers', 'Active_servers_by_FTP_Hunter.html')
    if path.isfile(file_path):
        try:
            webbrowser.open_new(file_path)
        except:
            update_button['state'], open_button['state'] = 'disabled', 'disabled'
            messagebox.showinfo("Error", "You may using a QT based desktop (eg. KDE-Plasma)\n"
                                         "Click the 'Active_servers/Active_servers_by_FTP_Hunter.html' file manually")
            update_button['state'], open_button['state'] = 'normal', 'normal'
    else:
        update_button['state'], open_button['state'] = 'disabled', 'disabled'
        messagebox.showinfo("Error", "First press on 'Update Server List'")
        update_button['state'], open_button['state'] = 'normal', 'normal'


root = Tk()
font1 = font.Font(family='Courier', size=25, weight='bold')
root.title('FTP Hunter by Naim')
root.configure(bg='#222222')
# root.geometry('+0+0')
root.resizable(False, False)
root.option_add('*Dialog.msg.font', 'Courier 20')
update_button = Button(root, text='Update Server List', command=run_server_status, bg='green', activebackground='blue',
                       bd=7, fg='#000000', font=font1, width=20, height=2)
open_button = Button(root, text='Show Server List', command=show_servers, bg='green', activebackground='blue',
                     bd=7, fg='#000000', font=font1, width=20, height=2)

open_button.pack(padx=40, pady=20)
update_button.pack(padx=40, pady=20)
root.mainloop()
