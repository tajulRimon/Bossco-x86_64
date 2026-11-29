#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Bossco.py - Main Launcher, Termux x86_64 er jonno
Fresh code - ager MyTool project er moto, kintu ei file e
Check Architecture key add kora hoyeche.

Menu:
  1. Run Tool (Device Info)
  2. Check Architecture     <-- notun key
  3. Check .so Files
  0. Exit

Chalao: python Bossco.py
"""
import os
import platform
import sys

from check_arch import check_so_files, get_arch_info, show_architecture


def show_device_info():
    print("\n===== Device Information =====")
    for key, value in get_arch_info().items():
        print(f"{key:16}: {value}")
    print("==============================\n")


def run_tool():
    """Main tool - ekhane Device Info dekhay, ar native module thakle test kore."""
    show_device_info()
    # Native module thakle test koro, na thakle Python ei cholbe
    try:
        import _nativeinfo
        print("Native module: FOUND")
        print("Native arch   :", _nativeinfo.get_native_arch())
        print("Native 64-bit :", _nativeinfo.is_64bit())
        print("")
    except ImportError:
        print("Native module: NOT BUILT YET")
        print("Build korte: bash build.sh")
        print("Native module charao Device Info / Arch Check cholbe.\n")


def show_menu():
    print("==============================")
    print("      Bossco / MyTool v2.0")
    print("  Termux x86_64 - LDPlayer")
    print("==============================")
    print("1. Run Tool (Device Info)")
    print("2. Check Architecture")
    print("3. Check .so Files")
    print("0. Exit")
    print("==============================")


def main():
    # Shurutei ekbar architecture janiye dao, jate bhul .so niye
    # somoy noshto na hoy.
    info = get_arch_info()
    print(f"Detected: {info['Machine']} ({info['Bits']}) - Python {info['Python']}")
    if info["Is x86_64"] == "No" and info["Is ARM64"] == "No":
        print(f"Warning: Machine {info['Machine']} - x86_64 / ARM64 na.")

    while True:
        show_menu()
        choice = input("Select: ").strip()
        if choice == "1":
            run_tool()
        elif choice == "2":
            show_architecture()
        elif choice == "3":
            check_so_files()
        elif choice == "0":
            print("Goodbye! Bossco bondho hocche.")
            break
        else:
            print("Invalid Option - 0, 1, 2, 3 er moddhe ekta dao.\n")


if __name__ == "__main__":
    main()
