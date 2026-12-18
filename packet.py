"""Educational text framing demo: length, UTF-8 payload, and CRC-32."""
import struct
import zlib

MAGIC = b"OG"
MAX_PAYLOAD = 1024


def encode(message: str) -> bytes:
    payload = message.encode("utf-8")
    if len(payload) > MAX_PAYLOAD:
        raise ValueError("Payload exceeds 1024 bytes")
    body = MAGIC + struct.pack(">H", len(payload)) + payload
    return body + struct.pack(">I", zlib.crc32(body))


def decode(frame: bytes) -> str:
    if len(frame) < 8 or frame[:2] != MAGIC:
        raise ValueError("Invalid frame header")
    size, = struct.unpack(">H", frame[2:4])
    if size > MAX_PAYLOAD or len(frame) != 8 + size:
        raise ValueError("Invalid frame length")
    expected, = struct.unpack(">I", frame[-4:])
    if expected != zlib.crc32(frame[:-4]):
        raise ValueError("Checksum mismatch")
    return frame[4:-4].decode("utf-8")


if __name__ == "__main__":
    demo = encode("Hello from an offline demo")
    print(demo.hex())
    print(decode(demo))
