# mfos-next-py core utilities sysmodule

import os
import socket
import datetime
from compact import unhandledException

mfosVer = "2026.12.22-py"
sections = ["core", "fsutils", "devtools"]
helpdir = f"{os.getcwd()}/docs"
user = os.getlogin()
hostOS = os.name
hostname = socket.gethostname()

def help():
    count_section = 0
    if not os.path.exists(helpdir):
        print("Help section directory does not exist!\nPlease make sure you have extracted all files.")
    else:
        for section in sections:
            try:
                with open(f"{helpdir}/{section}.mhs", "r") as file:
                    print(file.read())
                    count_section = count_section + 1
            except FileNotFoundError:
                print(f"Could not find help section {section}.mhs")
            except Exception as error:
                unhandledException(f"Could not load help section {section}.mhs", error)
        print(f"Loaded {count_section} help sections")

def about():
    print("MicroflashOS version:", mfosVer)
    print("Hostname:", hostname)
    print("Environment:", hostOS)
    print("Processors:", os.cpu_count())
    print("Logged in as", user)

def clock():
    print(datetime.datetime.now())

def clear():
    # thank you stack overflow
    os.system('cls' if os.name == 'nt' else 'clear')

def hostcmd(*command):
    print("To return to MicroflashOS press Ctrl+C\n")
    command = " ".join(command)
    os.system(command)
    print("\nWelcome back to MicroflashOS!")

def shutdown():
    print("Shutting down...\n")
    exit()

