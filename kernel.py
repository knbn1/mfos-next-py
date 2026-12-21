'''
not so ugly port of mfos-next from batch to python
by knbnoob1

https://github.com/knbn1/mfos-next-py
original mfos-next: https://github.com/knbn1/mfos-next
'''

print("[bootloader] INFO: begin boot process stage 0")

import os
import sys
from socket import gethostname
from importlib import import_module
from pickle import load
from compact import unhandledException
from compact import interrupt

# set variables

mfosVer = "2026.12.22-py"
mfos_modules = ["core", "fsutils", "devtools", "compact", "proctector"]
cmdlist = "commands.txt"

print("[bootloader] INFO: kernel filename:", sys.argv[0])
print("[bootloader] INFO: running on platform:", os.name)
print("[bootloader] INFO: python version:", sys.version)
print("[bootloader] INFO: loading bundled kernel into memory...")

# print version

print(f"[kernel] INFO: hello world, my version is {mfosVer}")

# load modules

print("[kernel] INFO: begin boot process stage 1")
print(f"[kmodsinit] INFO: loading {len(mfos_modules)} modules...")
for mod in mfos_modules:
    try:
        globals()[mod] = import_module(mod)
    except FileNotFoundError:
        print(f"[kmodsinit] ERROR: could not find sysmodule {mod}")
        exit()
    except Exception as error:
        print(f"[kmodsinit] ERROR: failed to load sysmodule {mod}: {error}")
        exit()
    else:
        print("[kmodsinit] INFO: loaded sysmodule", mod)

''''
get command list from a file with pickle
you can define the filename by setting the cmdlist variable, by default it is commands.txt
todo: replace with json encoding for human readable data
you can generate a command list file with the included cmdgen.py
'''

print("[kernel] INFO: begin boot process stage 2")

try:
    with open(cmdlist, "rb") as file:
        commands = load(file)
except FileNotFoundError:
    print(f"[kcmdinit] ERROR: could not find command list '{cmdlist}'")
    exit()
except Exception as error:
    print(f"[kcmdinit] ERROR: failed to load command list '{cmdlist}': {error}")
    exit()
else:
    print(f"[kcmdinit] INFO: loaded command list '{cmdlist}' with {len(commands)} commands")

print("[kernel] INFO: boot process completed")

# you can save an motd to motd.txt

try:
    with open("motd.txt", "r") as file:
        print("[kcmdinit] INFO: found motd.txt file, displaying...\n")
        print(file.read().rstrip())
except FileNotFoundError:
    print("\nWelcome to MicroflashOS Next - Ported to Python!\n")
    print("Available commands:", len(commands))
    print("Modules loaded:", len(mfos_modules))
    print("\nCtrl + C any time to terminate the current process.")

# command parser (apologies for the indents...)

try:
    while True:
        print(f"\n┌─[{os.getlogin()}@{gethostname()}] - [{os.getcwd()}]")
        user_input = input("└─[$] ")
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
# makes the force exit with ctrl+c look a bit better
except KeyboardInterrupt:
    print("\n\n[kernel] INFO: forcefully shutting down\n")
    exit()
