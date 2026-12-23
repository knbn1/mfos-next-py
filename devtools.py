# mfos-next-py debug tools

import devtools
import os
from proctector import proctector
from compact import forceshutdown

def tryauth():
    print("Triggering authentication process...")
    try:
        if os.path.exists("auth.yes"):
            os.remove("auth.yes")
        proctector()
        if os.path.exists("auth.yes"):
            print("Authentication successful.")
            os.remove("auth.yes")
        else:
            print("Failed to authenticate.")
    except FileNotFoundError:
        print("Proctector module not found!")

def gencmd(output):
    if output == '':
        print("Please specify a file to save to.")
    else:
        try:
            from cmdgen import gencmd
            if os.path.exists("auth.yes"):
                os.remove("auth.yes")
            proctector()
            if os.path.exists("auth.yes"):
                gencmd(output)
                os.remove("auth.yes")
            else:
                print("Failed to authenticate.\n"
                      "Could not generate command list.")
        except FileNotFoundError:
            print("cmdgen.py not found!")

def panic(process, error):
    print("Triggering a kernel panic...")
    forceshutdown(process, error)
