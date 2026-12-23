# mfos-next-py consolidations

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
