import unittest
from packet import encode, decode


class TestPacket(unittest.TestCase):
    def test_round_trip(self):
        for text in ("", "Hello", "Caf\u00e9", "x" * 1024):
            self.assertEqual(decode(encode(text)), text)

    def test_corruption(self):
        frame = bytearray(encode("hello"))
        frame[4] ^= 1
        with self.assertRaisesRegex(ValueError, "Checksum"):
            decode(bytes(frame))

    def test_invalid_size(self):
        with self.assertRaises(ValueError):
            encode("a" * 1025)
        with self.assertRaises(ValueError):
            decode(encode("hello")[:-1])


if __name__ == "__main__":
    unittest.main()
