# MAC Address Changer

A simple Python tool to change the MAC Address of a Linux network interface.

## Features

- Change MAC Address
- Validate MAC format
- Root privilege check
- Verify the new MAC after changing
- Colored output
- Easy to use

## Installation

```bash
git clone https://github.com/x0Code/mac-address-changer.git
cd mac-address-changer
chmod +x macchanger.py

===> Usage
sudo python3 macchanger.py -i eth0 -m 00:11:22:33:44:55
===> Example
sudo python3 macchanger.py --interface eth0 --mac 00:11:22:33:44:55
