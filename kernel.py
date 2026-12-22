'''
not so ugly port of mfos-next from batch to python
by knbnoob1

https://github.com/knbn1/mfos-next-py
original mfos-next: https://github.com/knbn1/mfos-next
'''

from os import name
import sys
from importlib import import_module

# set variables

mfosVer = "2026.12.22-py"
mfos_modules = ["core", "fsutils", "devtools", "compact", "proctector", "mfosh"]
cmdlist = "commands.txt"
motd = "motd.txt"

print("[bootloader] INFO: kernel filename:", sys.argv[0])
print("[bootloader] INFO: running on platform:", name)
print("[bootloader] INFO: python version:", sys.version)
print("[bootloader] INFO: loading bundled kernel into memory...")

# print version

print(f"[kernel] INFO: hello world, my version is {mfosVer}")

# load modules

print("[kernel] INFO: begin boot process stage 1")
print(f"[kmodsinit] INFO: loading {len(mfos_modules)} sysmodules...")

# define module load error
def loadModFail():
    print(f"[kernel] PANIC: one or more sysmodule dependencies unsatisfied!")
    print(f"[kernel] PANIC: force shutting down system...")
    exit()

for mod in mfos_modules:
    try:
        globals()[mod] = import_module(mod)
    except FileNotFoundError:
        print(f"[kmodsinit] ERROR: could not find sysmodule '{mod}'")
        loadModFail()
    except ModuleNotFoundError:
        print(f"[kmodinit] ERROR: a dependency of sysmodule '{mod}' could not be met!")
        loadModFail()
    except Exception as error:
        print(f"[kmodsinit] ERROR: failed to load sysmodule '{mod}': {error}")
        loadModFail()
    else:
        print("[kmodsinit] INFO: loaded sysmodule", mod)

print("[kernel] INFO: boot process completed")

# load motd
try:
    mfosh.motd(motd)
except Exception as error:
    print(f"[mfosh] ERROR: failed to load motd '{motd}': {error}")
    compact.forceshutdown("mfosh", error)

# load the mfosh shell
try:
    while True:
        mfosh.prompt()
# makes the force exit with ctrl+c look a bit better
except KeyboardInterrupt:
    print("\n\n[kernel] INFO: forcefully shutting down\n")
    exit()
except Exception as error:
    print(f"[mfosh] ERROR: failed to load command line: {error}")
    compact.forceshutdown("mfosh", error)
