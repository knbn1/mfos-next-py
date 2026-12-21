# mfos-next-py consolidations

def unhandledException(message, error):
    print(message)
    print("An unhandled exception has occurred:\n")
    print(error)
    print("\nPlease open an issue at https://github.com/knbn1/mfos-next-py")

def noPermission():
    print("You do not have read-write privileges!")

def invalidPath(object):
    print(f"Path '{object}' invalid!")

def interrupt(command):
    print(f"\n\n[kernel] ERROR: force-terminated current process '{command}'")
