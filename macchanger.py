#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
====================================================
 MAC Address Changer
----------------------------------------------------
 Author  : Mohamed Shaaban
 GitHub  : https://github.com/x0Code
====================================================
"""

import argparse
import os
import re
import subprocess
import sys

# ==============================
# Colors
# ==============================

GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
CYAN = "\033[96m"
BLUE = "\033[94m"
RESET = "\033[0m"


# ==============================
# Banner
# ==============================

def banner():
    print(f"""{CYAN}

  ███╗   ███╗ █████╗  ██████╗
  ████╗ ████║██╔══██╗██╔════╝
  ██╔████╔██║███████║██║
  ██║╚██╔╝██║██╔══██║██║
  ██║ ╚═╝ ██║██║  ██║╚██████╗
  ╚═╝     ╚═╝╚═╝  ╚═╝ ╚═════╝

    MAC Address Changer
    Version 1.0

{RESET}""")


# ==============================
# Check Root
# ==============================

def check_root():
    if os.geteuid() != 0:
        print(f"{RED}[-] Please run this script as root!{RESET}")
        sys.exit(1)


# ==============================
# Validate MAC Address
# ==============================

def validate_mac(mac):
    pattern = r"^([0-9A-Fa-f]{2}:){5}[0-9A-Fa-f]{2}$"
    return re.match(pattern, mac)


# ==============================
# Change MAC Address
# ==============================

def change_mac(interface, new_mac):

    print(f"{YELLOW}[+] Changing MAC Address...{RESET}")

    commands = [
        ["ifconfig", interface, "down"],
        ["ifconfig", interface, "hw", "ether", new_mac],
        ["ifconfig", interface, "up"]
    ]

    try:
        for command in commands:
            subprocess.run(command, check=True)

    except subprocess.CalledProcessError:
        print(f"{RED}[-] Failed to change MAC Address.{RESET}")
        sys.exit(1)


# ==============================
# Get Current MAC
# ==============================

def get_current_mac(interface):

    try:
        output = subprocess.check_output(
            ["ifconfig", interface]
        ).decode()

        match = re.search(
            r"\w\w:\w\w:\w\w:\w\w:\w\w:\w\w",
            output
        )

        if match:
            return match.group(0)

    except Exception:
        pass

    return None


# ==============================
# Footer
# ==============================

def footer():

    print(f"""{BLUE}

=========================================================
                Thanks for using my tool ❤️
=========================================================
=========================================================
      If this project helped you,
    don't forget to ⭐ the GitHub repository.
=========================================================

{RESET}""")


# ==============================
# Main
# ==============================

def main():

    banner()

    parser = argparse.ArgumentParser(
        description="Change the MAC Address of a Network Interface"
    )

    parser.add_argument(
        "-i",
        "--interface",
        required=True,
        help="Network Interface (Example: eth0)"
    )

    parser.add_argument(
        "-m",
        "--mac",
        required=True,
        help="New MAC Address"
    )

    args = parser.parse_args()

    check_root()

    if not validate_mac(args.mac):
        print(f"{RED}[-] Invalid MAC Address format!{RESET}")
        sys.exit(1)

    current = get_current_mac(args.interface)

    if current:
        print(f"{GREEN}[+] Current MAC Address : {current}{RESET}")

    change_mac(args.interface, args.mac)

    new_mac = get_current_mac(args.interface)

    if new_mac and new_mac.lower() == args.mac.lower():
        print(f"{GREEN}[✓] MAC Address changed successfully!{RESET}")
        print(f"{GREEN}[+] New MAC Address : {new_mac}{RESET}")
    else:
        print(f"{RED}[-] Something went wrong!{RESET}")

    footer()


if __name__ == "__main__":
    main()








# Author
# ------
# Mohamed Shaaban

# GitHub
# ------
# https://github.com/x0Code

# LinkedIn
# --------
# https://www.linkedin.com/in/mohamed-shaaban-yousef-08037941b/

# Facebook
# --------
# https://www.facebook.com/mhmd.sh.ban.529575

# Instagram
# ---------
# https://www.instagram.com/mohamedshaaban752?igsh=MXBscnA0OWVmd2Ftcw==

# Twitter (X)
# -----------
# https://x.com/mohamedsha3a

# Telegram
# --------
# https://t.me/NnetworkCode

# YouTube
# -------
# https://www.youtube.com/channel/UCvE1cQYF5vGck2RaedInWhQ

# Support ❤️
# ----------
# PayPal
# https://www.paypal.me/MSLiveKick