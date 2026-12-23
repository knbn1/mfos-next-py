'''
mfos-next-py command generator
this script is fully independent from mfos, can be run even without a functioning system
add your commands into the dictionary below and run the script
format: "[command]": [module].[command]
'''

# load modules to process commands

from importlib import import_module
from pickle import dump
from sys import argv

def cmdgenException(message, error):
    print(f"{message}\n{error}")
    print("\nPlease open an issue at https://github.com/knbn1/mfos-next-py")

def cmdgenModFail():
    print("[cmdgen] ERROR: one or more sysmodule dependencies unsatisfied!\n"
          "[cmdgen] ERROR: command list generation cannot continue!\n")
    exit()

sysModDeps = ["core", "fsutils", "devtools"]

for module in sysModDeps:
    try:
        globals()[module] = import_module(module)
        print("[cmdgen] INFO: loaded sysmodule", module)
    except FileNotFoundError:
        print(f"[cmdgen] ERROR: could not find sysmodule '{module}'")
        cmdgenModFail()
    except ModuleNotFoundError:
        print(f"[cmdgen] ERROR: a dependency of sysmodule '{module}' could not be met!")
        cmdgenModFail()
    except Exception as error:
        print(f"[cmdgen] ERROR: failed to load sysmodule '{module}': {error}")
        cmdgenModFail()

# add commands here

try:
    commands = {
        # core sysmodule
        "about": core.about,
        "clock": core.clock,
        "help": core.help,
        "clear": core.clear,
        "cat": core.cat,
        "echo": core.echo,
        "hostcmd": core.hostcmd,
        "shutdown": core.shutdown,
        # fsutils sysmodule
        "list": fsutils.list,
        "rm": fsutils.rm,
        "mkdir": fsutils.mkdir,
        "home": fsutils.home,
        "back": fsutils.back,
        "pwd": fsutils.pwd,
        "cd": fsutils.cd,
        "rename": fsutils.rename,
        "copy": fsutils.copy,
        "extract": fsutils.extract,
        # devtools
        "tryauth": devtools.tryauth,
        "gencmd": devtools.gencmd,
        "panic": devtools.panic
    }
except NameError:
    print("[cmdgen] ERROR: caught nameError exception!\n"
          "[cmdgen] ERROR: maybe some modules weren't loaded?")
    exit()

# generate and save to output

def gencmd(output):
    print(f"Generating commands list as {output}\n")
    try:
        with open(output, "wb") as file:
            dump(commands, file)
    except Exception as error:
        cmdgenException(f"Could not generate {output}!", error)
    else:
        print("Generated new commands list as", output)

'''
here we force it to standalone mode if argv[0] (the script filename) is cmdgen.py
there are probably better ways of doing this but it works
'''
if argv[0] == "cmdgen.py":
    print("\nRunning in standalone mode.\n")
    try:
        output = argv[1]
    except IndexError:
        print("\nPlease specify a file to save to.")
        exit()
    except Exception as error:
        cmdgenException(f"Unknown error in command list generation!", error)
    else:
        gencmd(output)
