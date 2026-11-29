# cython: language_level=3
"""Native Module Source - Cython diye x86_64 .so bananor jonno.
Termux e build korle ekhane asol x86_64 Bossco64.so toiri hobe.
Build: bash build.sh
"""

def get_native_arch():
    import platform
    return platform.machine()


def is_64bit():
    import struct
    return struct.calcsize("P") * 8 == 64


def hello():
    return "Hello from Bossco native module (x86_64)!"
