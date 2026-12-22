# mfos-next-py shell

import os
from socket import gethostname
from pickle import load

mfosVer = "2026.12.22-py"
cmdlist = "commands.txt"
homedir = os.getcwd()

def motd(motd):
    try:
        with open(motd, "r") as file:
            print("[mfosh] INFO: found motd.txt file, displaying...\n")
            print(file.read().rstrip())
    except FileNotFoundError:
        print("\nWelcome to MicroflashOS Next - Ported to Python!")
        print("Ctrl + C any time to terminate the current process.")

def mfosh():
    try:
        with open(f"{homedir}/{cmdlist}", "rb") as file:
            commands = load(file)
    except FileNotFoundError:
        print(f"[mfosh] ERROR: could not find command list '{cmdlist}'")
        exit()
    except Exception as error:
        print(f"[mfosh] ERROR: failed to load command list '{cmdlist}': {error}")
        exit()
    print(f"\n┌─[{os.getlogin()}@{gethostname()}] - [{os.getcwd()}]")
    user_input = input(f"└─[mfosh {mfosVer}] ")
    if user_input == "":
        print("\nInvalid command.")
    else:
        cmdline = user_input.split(' ')
        command = cmdline[0]
        args = cmdline[1:]
        print("") # empty line
        if command in commands:
            try:
                commands[command](*args)
            except TypeError as error:
                print("A TypeError exception has occured.\nMaybe you haven't specified an argument?\n")
                print(error)
            except Exception as error:
                unhandledException(f"Could not execute command {command}!", error)
            except KeyboardInterrupt:
                interrupt(command)
        else:
            print("Invalid command.")
