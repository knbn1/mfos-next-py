# mfos-next-py core utilities sysmodule

import os
import datetime
from socket import gethostname
from compact import unhandledException

# get version from version.txt

with open("version.txt") as verfile:
    mfosVer =  verfile.readline().strip("\n")

sections = ["core", "fsutils", "devtools"]
helpdir = f"{os.getcwd()}/docs"

def help():
    count_section = 0
    if not os.path.exists(helpdir):
        print("Help section directory does not exist!\n"
              "Please make sure you have extracted all files.")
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
    print(f"MicroflashOS version: {mfosVer}\n"
          f"Hostname: {gethostname()}\n"
          f"Environment: {os.name}\n"
          f"Processors: {os.cpu_count()}\n"
          f"Logged in as {os.getlogin()}")

def clock():
    print(datetime.datetime.now())

def cat(target):
    try:
        with open(target, "r") as file:
            print(file.read())
    except FileNotFoundError:
        print(f"Could not find text file '{target}'!")
    except Exception as error:
        unhandledException(f"Could not load text file '{target}'", error)

def echo(*text):
    try:
        text = " ".join(text)
        print(text)
    except Exception as error:
        unhandledException(f"Could not print text '{text}'!", error)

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

