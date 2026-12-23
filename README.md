# Welcome to MicroflashOS Next! Now in Python!

A port of [MicroflashOS Next](https://github.com/knbn1/mfos-next) to Python, with many enhancements and improvements along the way.

> [!TIP]
> Microflash Operating System Next (MicroflashOS Next or mfos-next) is a "fantasy operating system".
> 
> It is primarily centered around [the MicroflashOS lore file](https://knbn1.github.io/sitefiles/microflash/mfos-lore.txt), as a result any names mentioned in the code are references to the lore.

## Why?

Originally it was written with Batch but it was a pain to debug and it not being cross-platform meant that development was limited by the underlying Windows operating system, which we all know absolutely sucks nowadays.

I've been using Wine to develop it on Linux, which was fine for all intents and purposes but there were a decent amount of compatibility problems when switching between Windows and Wine.

Having switched to Linux for well over 2 years now, I think it's about time I left Windows behind to create a more open and cross-platform MicroflashOS.

Also I've started to take Python classes at school and this sounds like a good place to improve my skills.

## Progress Report

### Additions to the Python port

- Several commands in `fsutils`: `extract`, `pwd`
- Several commands in `devtools`: `tryauth`, `gencmd`, `panic`
- Several functions in `compact.py`: `noPermission(path)`, `invalidPath(object)`, `interrupt(command)`,`forceshutdown(process, error)`
- Simplified command generation with `cmdgen.py`
- MicroflashOS Protector now has an improved authorization mechanism, you now need to answer a small math question
- Better handling of termination via Python's `KeyboardInterrupt`
- Better command processing with the new MicroflashOS Shell (`mfosh.py`)
- `PANIC` error level
- Instead of one `echo` command for both text and files, it's now split into `cat` (for text files) and `echo` (for text in console)
- `mfosh` style based on [oh-my-zsh](https://ohmyz.sh/)'s `duellj` theme
- `hostcmd` compatibility layer (inbuilt, supersedes `winflash` from [mfos-next-packages](https://github.com/knbn1/mfos-next-packages)) can execute both Windows and *nix programs from MicroflashOS

### What has been ported:

- Most of the kernel (`kernel.py`) 
- Command processor (`cmd.mcm` as `mfosh.py`)
- Message Of The Day functionality (create `motd.txt` with text of your choice in the same directory as the Python scripts)
- Core utilities (`core.mcm`) as `core.py`, this includes commands such as `about`, `clock` and `shutdown`
- File management tools (`fsutils.mcm`) as `fsutils.py`, things like `mkdir`, `rmdir`, `cd`
- MicroflashOS Protector (`proctector.mcm`) as `proctector.py`.
- Loading help sections with `help` (included inside `core.py`)
- Developer tools (`devtools.mcm`) as `devtools.py` although its purpose is drastically different now. 
- MicroflashOS Consolidations (`compact.mcm`) as `compact.py`
- A good portion of variable names have been preserved.

### To-do (priority sorted from highest to lowest):

- ~~Improve command handling~~ (?)
- Implement local package support (neopykg heh)
- ~~Implement loading/reading help sections~~
- ~~Implement `proctector.mcm`~~

### What may not be ported:

- Functions for user creation, deletion and switching (`userspace.mcm`): Not really necessary.
- Logging and command history functions: Too much work, and will likely bloat the OS. Exception handling is more than enough.

### What will absolutely not be ported:

- Devices (memory sectors, neopkg cache, etc): No longer needed as we are executing the scripts directly.
- MicroflashOS Next Package Manager (`neopkg.mcm`) and by extension all packages in the [mfos-next-packages repository](https://github.com/knbn1/mfos-next-packages): We'll rebuild package management from the ground up.

Note that this time round I'm willing to sacrifice a bit of the lore for a more functional system. My stubbornness ruined a few things in the original mfos-next project.

## Installation Instructions

### For the latest commit:
`git clone` or download the ZIP file from the green Code button up top. 

Extract everything, then run `kernel.py`.

### For releases:
Download `mfos-next-py.zip` and extract it somewhere. Then run `kernel.py`.

## Uninstalling

Delete all the Python (`.py`) scripts, `commands.txt`, `README.md` and the folder `docs`. Also delete `__pycache__` if it is present. 

# My stance on the usage of AI

I think it's fine *as a learning tool*. 

I myself have consulted Google Gemini a few times while developing this project to help with some things I had no clue of how to make, such as the command parser (which recursively generates a list of variables from the user input to use as arguments).

However, I strictly believe that you should take the time to de-slop or "humanize" your code. How? Try rewriting it, doing your due research so you actually understand how it works and can write it by yourself the next time.

You cannot simply copy paste an AI's output and put it into your pull request or build your code from scratch with AI assistance.
