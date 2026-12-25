PortPeek
A lightweight Linux inspection toll built with Python.

PortPeek is a terminal-based utility for inspecting network connections, connected USB device and system info.

Features
Network inspector - Displays network info and checks selected TCP ports on a target host.
USB inspector - Lists connected USB devices, including their bus, device, vendor and product ID.
USB hotplug monitor - Detects live USB device connections and disconnections.
System info - Displays OS, architecture, hostname, Python version, CPU count and memory info.

! REQUIREMENTS !
Linux
Python3
lsusb (usbutils package)

usbutils:
sudo dnf install usbutils (Fedora)
sudo apt install usbutils (Ubuntu/Debian)
sudo pacman -S usbutils (Arch Linux)
sudo zypper install usbutils (openSUSE)
sudo apk add usbutils (Alpine)

Installation process:
git clone https://github.com/Iv4e12/portseek
cd portpeek

Running PortPeek:
python3 main.py

A limited web demo is available in 
https://iv4e12.github.io/demoportpeek/

The demo includes sample system info and usb inspection modules. Network inspection and real hardware access require th e actual Python app.

Safety
Only scan devices and hosts that yo own or have explicit permission to test.
