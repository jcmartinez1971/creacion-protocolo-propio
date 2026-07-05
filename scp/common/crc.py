"""
Funciones CRC32.
"""

import zlib

def calculate(data: bytes) -> int:
    return zlib.crc32(data) & 0xffffffff
