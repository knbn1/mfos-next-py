# mfos-next-py fsutils sysmodule

import os
import shutil
from compact import unhandledException
from compact import noPermission
from compact import invalidPath
from compact import forceshutdown

homedir = os.getcwd()

def pwd():
    try:
        print(os.getcwd())
    except Exception as error:
        unhandledException(f"Could not print working directory!", error)

def cd(directory):
    try:
        os.chdir(directory)
    except FileNotFoundError:
        invalidPath(directory)
    except Exception as error:
        unhandledException(f"Could not change current directory to '{directory}'!", error)
    else:
        print("Current working directory:", os.getcwd())

def list():
    for path in os.listdir(os.getcwd()):
        print(path)

def rm(rm):
    try:
        os.remove(rm)
    except FileNotFoundError:
        invalidPath(rm)
    except PermissionError:
        noPermission(rm)
    # this part runs when the target a directory
    except IsADirectoryError:
        try:
            shutil.rmtree(rm)
        except FileNotFoundError:
            invalidPath(rm)
        except PermissionError:
            noPermission(rm)
        except Exception as error:
            unhandledException(f"Failed to delete path '{rm}'!", error)
        else:
            print(f"Deleted directory '{rm}'")
    except Exception as error:
        unhandledException(f"Failed to delete file '{rm}'!", error)
    else:
        print(f"Deleted file '{rm}'")

def mkdir(mkdirs):
    if os.path.exists(mkdirs):
        print(f"Directory '{mkdirs}' already exists!")
    else:
        try:
            os.makedirs(mkdirs)
        except PermissionError:
            noPermission(os.getcwd())
        except Exception as error:
            unhandledException(f"Failed to create path '{mkdirs}'!", error)
        else:
            print(f"Created path '{mkdirs}'")

def home():
    try:
        os.chdir(homedir)
    except FileNotFoundError:
        print("Home directory does not exist!\n"
              "Seriously though, what have you done?!")
        forceshutdown("fsutils", f"home directory '{homedir}' does not exist")
    except PermissionError:
        noPermission(homedir)
    except Exception as error:
        unhandledException(f"Failed to change current working directory to home directory!", error)
        forceshutdown("fsutils", error)
    else:
        print("Back to home directory:\n")
        print(os.getcwd())

def back():
    print("Going up one level.")
    os.chdir('../')

def rename(oldname, newname):
    try:
        os.rename(oldname, newname)
    except FileNotFoundError:
        invalidPath(oldname)
    except PermissionError:
        noPermission(oldname)
    except Exception as error:
        unhandledException(f"Failed to rename '{oldname}'!", error)
    else:
        print(f"Renamed '{oldname}' to '{newname}'")

def copy(type, source, destination):
    if not os.path.exists(source):
        invalidPath(source)
    elif os.path.exists(destination):
        print(f"Path '{destination}' already exists!")
    else:
        if type == "directory":
            try:
                shutil.copytree(source, destination, symlinks=False)
            except PermissionError:
                noPermission(destination)
            else:
                print(f"Copied directory '{source}' to '{destination}'")
        elif type == "file":
            try:
                shutil.copy(source, destination, follow_symlinks=False)
            except PermissionError:
                noPermission(destination)
            else:
                print(f"Copied file '{source}' to '{destination}'")
        else:
            print("Please specify a type to copy: file or folder")

def extract(file, destination):
    try:
        shutil.unpack_archive(file, destination)
    except PermissionError:
        noPermission(destination)
    except FileNotFoundError:
        invalidPath(file)
    except shutil.ReadError:
        print("Could not read archive! Is it in the correct (.zip) format?")
    except Exception as error:
        unhandledException(f"Failed to extract '{file}' to '{destination}'!", error)
    else:
        print(f"Extracted contents of '{file}' to '{destination}'")
