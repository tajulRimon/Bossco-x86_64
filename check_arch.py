#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
check_arch.py - Check Architecture module
Termux x86_64 er jonno, LDPlayer Android 13 e cholar moto.

Kaaj:
- Python / System / Machine / Bits dekhay
- Android getprop theke Model / Brand / Version dekhay
- Folder er kono .so file er ELF header pore bole
  seta ARM64 / ARM32 / x86_64 / x86 kina,
  ar bortoman device e cholbe kina.
"""
import os
import platform
import struct
import subprocess
import sys

# ELF e_machine number -> naam
MACHINE_NAMES = {
    3: "x86 32-bit",
    40: "ARM 32-bit",
    62: "x86_64",
    183: "ARM64 / AArch64",
}


def _getprop(key, default="N/A"):
    try:
        out = subprocess.check_output(
            ["getprop", key], text=True, timeout=3
        ).strip()
        return out or default
    except Exception:
        return default


def get_arch_info():
    machine = platform.machine()
    bits = struct.calcsize("P") * 8
    return {
        "System": platform.system(),
        "Machine": machine,
        "Bits": f"{bits}-bit",
        "Python": sys.version.split()[0],
        "Is x86_64": "Yes" if machine in ("x86_64", "AMD64") else "No",
        "Is ARM64": "Yes" if machine in ("aarch64", "arm64") else "No",
        "Is 32-bit": "Yes" if bits == 32 else "No",
        "Expected .so": "Bossco64.so (x86_64)" if machine in ("x86_64", "AMD64") else (
            "Bossco64.so (ARM64)" if machine in ("aarch64", "arm64") else "Unknown"
        ),
        "Android Model": _getprop("ro.product.model"),
        "Android Brand": _getprop("ro.product.brand"),
        "Android Version": _getprop("ro.build.version.release"),
        "Android SDK": _getprop("ro.build.version.sdk"),
    }


def show_architecture():
    print("\n===== Check Architecture =====")
    for key, value in get_arch_info().items():
        print(f"{key:16}: {value}")
    info = get_arch_info()
    print("")
    if info["Is x86_64"] == "Yes":
        print("Result: Tumi x86_64 (64-bit) chalaccho.")
        print("Tomar lagbe x86_64 Bossco64.so.")
        print("ARM64 er Bossco64.so ekhane cholbe NA.")
    elif info["Is ARM64"] == "Yes":
        print("Result: Tumi ARM64 chalaccho.")
        print("Tomar lagbe ARM64 Bossco64.so.")
        print("x86_64 er Bossco64.so ekhane cholbe NA.")
    else:
        print(f"Result: Machine {info['Machine']} - sei onujayi .so lagbe.")
    print("==============================\n")


def check_so_file(path):
    """Ekta .so file er ELF header pore architecture ber kore.

    Returns: dict, ba None jodi file na thake / ELF na hoy.
    Code extract kore na, shudhu header er e_machine pore.
    """
    if not os.path.exists(path):
        return None
    try:
        with open(path, "rb") as f:
            header = f.read(64)
        if len(header) < 20 or header[:4] != b"\x7fELF":
            return {"file": path, "error": "ELF file na"}
        ei_class = header[4]  # 1 = 32-bit, 2 = 64-bit
        e_machine = struct.unpack("<H", header[18:20])[0]
        name = MACHINE_NAMES.get(e_machine, f"Unknown ({e_machine})")
        current = platform.machine()
        # bortoman machine er sathe mil ache kina
        if current in ("x86_64", "AMD64"):
            will_run = e_machine == 62
        elif current in ("aarch64", "arm64"):
            will_run = e_machine == 183
        else:
            will_run = False
        return {
            "file": path,
            "class": f"{ei_class * 32}-bit",
            "machine_code": e_machine,
            "machine": name,
            "will_run_here": "Yes" if will_run else "No",
        }
    except Exception as e:
        return {"file": path, "error": str(e)}


def check_so_files():
    print("\n===== Check .so Files =====")
    found = False
    for name in ("Bossco64.so", "Bossco32.so", "_nativeinfo.so"):
        # _nativeinfo*.so o khujo
        if name == "_nativeinfo.so":
            continue
        result = check_so_file(name)
        if result is None:
            print(f"{name:15}: File pai nai (folder e nai)")
            continue
        found = True
        if "error" in result:
            print(f"{name:15}: {result['error']}")
        else:
            print(f"{name:15}: {result['machine']} ({result['class']})")
            print(f"{'':15}  Cholbe ekhane? {result['will_run_here']}")
    # _nativeinfo*.so glob
    import glob
    for path in sorted(glob.glob("_nativeinfo*.so")):
        result = check_so_file(path)
        if result and "error" not in result:
            print(f"{path:15}: {result['machine']} ({result['class']})")
            print(f"{'':15}  Cholbe ekhane? {result['will_run_here']}")
            found = True
    if not found:
        print("\nKono .so pai nai. Build korte: bash build.sh")
    print("===========================\n")
