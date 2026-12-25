A lightweight Linux inspection toolkit built with python.

Portpeek provides a collection of terminal-based tools for inspecting network connections, USB devices, system info and storage devices.

Features
Network inspector
-Displays the local hostname and IP address.
-Resolves target hostnames.
-Checks selected TCP ports.
-Identifies common network services.
USB inspector
-Lists connected USB devices.
-Displays bus and device numbers.
-Shows vendor and product IDs.
-Includes USB hotplug monitoring to detect device connections and disconnections.
System information
-Operating system and release.
-System architecture
-Hostname and Python version.
-CPU core count.
-Memory usage information
Storage inspector
-Lists disks and partitions.
-Displays storage capacity and filesystem types.
-Shows mount points.
-Reports used and available filesystem space.

Requirements
-Linux
-Python3
-lsusb from usbutils
-lsblk and df system utilites

Installing USB utilities
Distro             Command
Fedora             sudo dnf install usbutils
Ubuntu/Debian      sudo apt install usbutils
Arch Linux         sudo pacman -S usbutils
openSUSE           sudo zypper install usbutils
Alpine             sudo apk add usbutils

Installation
Clone the repo:
git clone github.com/Iv4e12/portpeek
cd portpeek

Run PortPeek:
python3 main.py

Project structure

portpeek/
--main.py
--README.md
--docs/
| index.html
| style.css
| script.js
|
-----portpeek/
  |--__init__.py
  |--network.py
  |--usb.py
  |--system.py
  |--storage.py

Web Demo
A limited browser demo is available through github pages at iv4e12.github.io/demoportpeek
The demo has simulated system inforamtion, USB inspector and storage inspector modules.
Network inspection requires the actual Python app.

Safety
Only scan devices and hosts that you own or have explicit permission to test.
