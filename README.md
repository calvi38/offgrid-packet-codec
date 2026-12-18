# OFFGRID Packet Codec

An educational Python prototype inspired by the OFFGRID Messenger personal embedded-systems concept. It demonstrates how a short text message can be framed, represented as bytes, and checked for accidental corruption.

## Run

```sh
python packet.py
python -m unittest -v
```

## Format

| Field | Bytes |
| --- | ---: |
| Magic (OG) | 2 |
| Payload length, big-endian | 2 |
| UTF-8 payload | 0–1024 |
| CRC-32 of preceding bytes | 4 |

This is a local software demo. It does not transmit radio signals or implement real hardware, encryption, authentication, or an operational communications system. Developed as an AI-assisted portfolio starter.
