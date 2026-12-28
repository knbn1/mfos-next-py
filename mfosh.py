# mfos-next-py shell (mfosh)

import os
from socket import gethostname
from pickle import load
from compact import forceshutdown
from compact import interrupt
from compact import execrunner
from compact import ExecutionError

# get version from version.txt

with open("version.txt") as verfile:
    mfosVer =  verfile.readline().strip("\n")

cmdlist = "commands.txt"
homedir = os.getcwd()

def motd(motd):
    try:
        with open(motd, "r") as file:
            print("[mfosh] INFO: found motd.txt file, displaying...\n")
            print(file.read().rstrip())
    except FileNotFoundError:
        print("\nWelcome to MicroflashOS Next - Ported to Python!\n"
              "Ctrl + C at any time to terminate the current process.")

def prompt():
    ''''
    gets command list from a file with pickle
    you can define the filename by setting the cmdlist variable, by default it is commands.txt
    todo: replace with json encoding for human readable data
    you can generate a command list file with the included cmdgen.py
    '''
    try:
        with open(f"{homedir}/{cmdlist}", "rb") as file:
            commands = load(file)
    except FileNotFoundError:
        print(f"\n[mfosh] ERROR: could not find command list '{cmdlist}'")
        forceshutdown("mfosh", "command list not found")
    except Exception as error:
        print(f"\n[mfosh] ERROR: failed to load command list '{cmdlist}': {error}")
        forceshutdown("mfosh", error)
    print(f"\n┌─[{os.getlogin()}@{gethostname()}] - [{os.getcwd()}]")
    user_input = input(f"└─[mfosh {mfosVer}] ")
    if user_input == "":
        print("\nInvalid command.")
    else:
        cmdline = user_input.split(' ')
        command = cmdline[0]
        args = cmdline[1:]
        try:
            execrunner(command, args)
        except ExecutionError:
            print("") # empty line
            if command in commands:
                try:
                    commands[command](*args)
                except TypeError as error:
                    print("A TypeError exception has occurred.\n"
                        "Maybe you haven't specified proper arguments?\n")
                    print(error)
                except Exception as error:
                    unhandledException(f"Could not execute command {command}!", error)
                except KeyboardInterrupt:
                    interrupt(command)
            else:
                print("Invalid command.")
