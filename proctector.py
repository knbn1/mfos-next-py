# mfos-next-py proctector sysmodule

from random import randrange
import datetime

def proctector():
    a, b = randrange(1, 10, 1), randrange(1, 10, 1)
    try:
        ans = int(input(f"\nSolve the equation to authenticate: {a} + {b} = "))
    except ValueError:
        print("\nInvalid input.\n"
              "\nCouldn't authenticate, operation was cancelled.")
    else:
        if ans == a + b:
            print("\nAuthenticated!\n")
            with open ("auth.yes", "w") as key:
                print(f"Authentication time: {datetime.datetime.now()}", file=key)
        else:
            print("\nIncorrect answer!\n"
                  "\nCould not authenticate, operation cancelled.\n")
