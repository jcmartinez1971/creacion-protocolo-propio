"""
Implementación de una trama SCP.
"""

from dataclasses import dataclass
import struct

from scp.common.crc import calculate

from scp.link.constants import *

from scp.link.exceptions import *

@dataclass
class SCPFrame:

    source: int

    destination: int

    payload: bytes

    sequence: int = 0

    frame_type: int = FRAME_TYPE_DATA

    flags: int = FLAG_NONE

    version: int = SCP_VERSION

    magic: bytes = SCP_MAGIC

    def serialize(self):

        if len(self.payload) > MAX_PAYLOAD_SIZE:
            raise PayloadTooLarge()

        header = struct.pack(
            HEADER_FORMAT,
            self.magic,
            self.version,
            self.frame_type,
            self.flags,
            HEADER_SIZE,
            self.sequence,
            self.source,
            self.destination,
            len(self.payload),
        )

        crc = calculate(header + self.payload)

        return (
            header
            + self.payload
            + struct.pack("!I", crc)
        )

    @classmethod
    def deserialize(cls, raw):

        if len(raw) < HEADER_SIZE + CRC_SIZE:
            raise InvalidFrame()

        header = raw[:HEADER_SIZE]

        (
            magic,
            version,
            frame_type,
            flags,
            header_length,
            sequence,
            source,
            destination,
            payload_length,
        ) = struct.unpack(
            HEADER_FORMAT,
            header,
        )

        payload_start = HEADER_SIZE

        payload_end = payload_start + payload_length

        payload = raw[payload_start:payload_end]

        received_crc = struct.unpack(
            "!I",
            raw[payload_end:payload_end + 4],
        )[0]

        calculated_crc = calculate(header + payload)

        if calculated_crc != received_crc:
            raise InvalidCRC()

        return cls(
            source=source,
            destination=destination,
            payload=payload,
            sequence=sequence,
            frame_type=frame_type,
            flags=flags,
            version=version,
            magic=magic,
        )

    def dump(self):

        print()

        print("=========== SCP FRAME ===========")

        print(f"Magic       : {self.magic}")

        print(f"Version     : {self.version}")

        print(f"Type        : {self.frame_type}")

        print(f"Sequence    : {self.sequence}")

        print(f"Source      : {self.source}")

        print(f"Destination : {self.destination}")

        print(f"Payload Len : {len(self.payload)}")

        print(f"Payload     : {self.payload!r}")

        print("================================")

        print()
