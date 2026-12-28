'''
not so ugly port of mfos-next from batch to python
by knbnoob1

https://github.com/knbn1/mfos-next-py
original mfos-next: https://github.com/knbn1/mfos-next
'''

from os import name
import sys
from importlib import import_module

# get version from version.txt

with open("version.txt") as verfile:
    mfosVer =  verfile.readline().strip("\n")

# set variables

sysModDeps = ["core", "fsutils", "devtools", "compact", "proctector", "mfosh"]
cmdlist = "commands.txt"
motd = "motd.txt"
kernelVer = "2026.12.28-py"

print(f"[bootloader] INFO: kernel filename: {sys.argv[0]}\n"
      f"[bootloader] INFO: running on platform: {name}\n"
      f"[bootloader] INFO: python version: {sys.version}\n"
       "[bootloader] INFO: loading bundled kernel into memory...")
      f"[kernel] INFO: hello world, my version is {mfosVer}")

# print version

if mfosVer == kernelVer:
    print("[kernel] INFO: version string valid!\n"
else:
    print("[kernel] PANIC: version mismatch!\n"
         f"[kernel] PANIC: expected {kernelVer} but got {mfosVer} instead!\n"
          "[kernel] PANIC: force shutting down system...")
    exit()

# load modules

print("[kernel] INFO: begin boot process stage 1\n"
      "[kmodsinit] INFO: loading sysmodules...")

# define module load error
def loadModFail():
    print("[kernel] PANIC: one or more sysmodule dependencies unsatisfied!\n"
          "[kernel] PANIC: force shutting down system...")
    exit()

for sysmodule in sysModDeps:
    try:
        globals()[sysmodule] = import_module(sysmodule)
        print("[kmodsinit] INFO: loaded sysmodule", sysmodule)
    except FileNotFoundError:
        print(f"[kmodsinit] ERROR: could not find sysmodule '{sysmodule}'")
        loadModFail()
    except ModuleNotFoundError:
        print(f"[kmodinit] ERROR: a dependency of sysmodule '{sysmodule}' could not be met!")
        loadModFail()
  #  except Exception as error:
   #     print(f"[kmodsinit] ERROR: failed to load sysmodule '{sysmodule}': {error}")
    #    loadModFail()

print(f"[kmodsinit] INFO: loaded {len(sysModDeps)} sysmodules")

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
