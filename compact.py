# mfos-next-py consolidations

import os
homedir = os.getcwd()

class ExecutionError(Exception):
    pass

def unhandledException(message, error):
    print(message)
    print("An unhandled exception has occurred:\n")
    print(error)
    print("\nPlease open an issue at https://github.com/knbn1/mfos-next-py")

def noPermission(path):
    print(f"You do not have read-write privileges to '{path}'!\nOperation failed.")

def invalidPath(object):
    print(f"Path '{object}' invalid!")

def interrupt(command):
    print(f"\n\n[kernel] ERROR: force-terminated process '{command}'")

def forceshutdown(process, error):
    print(f"\n[kernel] PANIC: unexpected error during execution of '{process}'\n"
          f"[kernel] PANIC: reported error: {error}\n"
          "[kernel] PANIC: forcibly shutting down to prevent further collateral damage...")
    exit()

'''
this thing...
DO NOT GENERATE A COMMAND ENTRY WITH CMDGEN TO CALL FROM MFOSH AS IT IS CALLED AUTOMATICALLY
this is basically a function for executing a python script from packages/*.py
will be used in the future for package installation
right now it can only execute code from a script, it cannot yet parse arguments or do any other fun stuff
note 2 self: rewrite using os.system(python3)
but we need to find a way to clean up any error codes
...help?
orrr maybe we can do it like the old mfos-next where we had neopkg exec but cmon who wants to do that?
'''

def execrunner(command, args):
    installed = os.listdir(f"{homedir}/packages")
    if f"{command}.py" in installed:
        with open(f"{homedir}/packages/{command}.py", "r") as program:
            progcode = program.read()
        print("")
        try:
            exec(progcode)
        except Exception as error:
            unhandledException(f"Could not execute program '{command}'!", error)
    else:
        raise ExecutionError()
