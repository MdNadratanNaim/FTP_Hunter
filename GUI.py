import sys
import runpy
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


def run_server_status():
    update_button['state'], open_button['state'] = 'disabled', 'disabled'
    wait_message = Label(root, text='Wait, Updating...', fg='blue', font=font1, width=19, height=2)
    wait_message.pack(padx=20, pady=20)
    root.update()
    runpy.run_path(path.join(base_path, 'Server_status.py'))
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
