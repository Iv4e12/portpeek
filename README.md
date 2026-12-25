# PortPeek

A lightweight Linux system inspection toolkit written in Python.

PortPeek gives you a simple terminal menu for checking network info, USB devices, system details, and storage.

## Features

- **Network Inspector** — Shows network info, lets you resolve hosts, and scans a fixed set of TCP ports.
- **USB Inspector** — Lists connected USB devices and their details.
- **USB Hotplug Monitor** — Catches when USB devices get plugged in or yanked out.
- **System Information** — Shows your OS, hardware architecture, CPU, memory, and Python version.
- **Storage Inspector** — Shows storage devices, filesytems, mount points, and disk usage.

## Requirements

- Linux
- Python 3
- `lsusb` for USB inspection (`usbutils` package)
- `lsblk` and `df` for storage inspection

## Installation

Clone the repo:

git clone https://github.com/Iv4e12/portpeek.git
cd portpeek

Run PortPeek:

python3 main.py

## Download

Pre-built Linux executables are on the [Releases](https://github.com/Iv4e12/portpeek/releases) page.

Download the ZIP archive, extract it, and run the binary from a terminal:

./portpeek

## Building

You can package PortPeek into a standalone exectuable with PyInstaller:

pip install pyinstaller
pyinstaller --onefile main.py --name portpeek

The executable ends up in `dist/`.

## How It Was Made

I wrote PortPeek in Python and relied on Linux system utilities to pull machine details. One of the trickier parts was figuring out how to call and read the required system commands relably.
