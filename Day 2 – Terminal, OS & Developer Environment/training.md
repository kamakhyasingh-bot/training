# Terminal Fundamentals and Linux Basics

## Linux Filesystem Hierarchy

| Path | Description |
| :--- | :--- |
| `/` | The top-level directory is the root filesystem. It contains all the files required to boot the operating system before other filesystems are mounted, and the necessary files to boot the other filesystems. |
| `/bin` | Contains essential command binaries. |
| `/boot` | Consists of the static bootloader, kernel executable, and files required to boot the Linux OS. |
| `/dev` | Contains device files to facilitate access to every hardware device attached to the system. |
| `/etc` | Local system configuration files. These configuration files for the installed applications may also be saved in this directory. |
| `/home` | Each user on the system has a subdirectory here for storage. |
| `/lib` | Shared library files that are required for system boot. |
| `/media` | External removable media devices such as USB drives are mounted here. |
| `/mnt` | Temporary mount point for regular filesystems. |
| `/opt` | Optional files such as third-party tools can be saved here. |
| `/root` | The home directory for the root user. |
| `/sbin` | This directory contains executables used for system administration (binary system files). |
| `/tmp` | The operating system and many programs use this directory to store temporary files. This directory is generally cleared upon system boot and may be deleted at other times without warning. |
| `/usr` | Contains executables, libraries, man files, etc. |
| `/var` | This directory contains variable data files such as log files, email in-boxes, web application-related files, cron files, and more. |

# Essential Linux Commands

| No. | Command | Description |
| :--- | :--- | :--- |
| 1 | `man` | Opens man pages for the specified tool. |
| 2 | `-h` | Prints the help page of the tool. |
| 3 | `pwd` | Returns working directory name. |
| 4 | `ls` | Lists directory contents. |
| 5 | `tree` | Lists the contents of a directory recursively. |
| 6 | `cd` | Changes the directory. |
| 7 | `clear` | Clears the terminal. |
| 8 | `touch` | Creates an empty file. |
| 9 | `mkdir` | Creates a directory. |
| 10 | `mv` | Move or rename files or directories. |
| 11 | `cp` | Copy files or directories. |
| 12 | `locate` | Uses the locale database to find contents on the system. |
| 13 | `cat` | Concatenate and print files. |
| 14 | `more` | Pager that is used to read STDOUT or files. |
| 15 | `head` | Prints the first ten lines of STDOUT or a file. |
| 16 | `tail` | Prints the last ten lines of STDOUT or a file. |
| 17 | `whoami` | Displays current username. |
| 18 | `id` | Returns users identity. |
| 19 | `hostname` | Sets or prints the name of the current host system. |
| 20 | `uname` | Prints operating system name. |
| 21 | `ifconfig` | The ifconfig utility is used to assign or view an address to a network interface and/or configure network interface parameters. |
| 22 | `ip` | Ip is a utility to show or manipulate routing, network devices, interfaces, and tunnels. |
| 23 | `netstat` | Shows network status. |
| 24 | `env` | Prints environment or sets and executes a command. |
| 25 | `who` | Displays who is logged in. |
| 26 | `passwd` | Changes user password. |
| 27 | `useradd` | Creates a new user or update default new user information. |
| 28 | `userdel` | Deletes a user account and related files. |
| 29 | `addgroup` | Adds a group to the system. |
| 30 | `delgroup` | Removes a group from the system. |