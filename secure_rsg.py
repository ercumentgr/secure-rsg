import os
import hmac
import hashlib
import time

class SecureRSG:
    """
    Kriptografik Güçlü Rastgele Sayı Üreteci (CSPRNG)
    HMAC-DRBG mantığı ile tasarlanmıştır
    """

    def __init__(self):
        entropy = os.urandom(64)
        nonce = time.time_ns().to_bytes(8, "big")

        self.key = b"\x00" * 32
        self.value = b"\x01" * 32

        seed = entropy + nonce
        self._update(seed)

    def _hmac(self, key, data):
        return hmac.new(key, data, hashlib.sha256).digest()

    def _update(self, seed=b""):
        self.key = self._hmac(self.key, self.value + b"\x00" + seed)
        self.value = self._hmac(self.key, self.value)

        if seed:
            self.key = self._hmac(self.key, self.value + b"\x01" + seed)
            self.value = self._hmac(self.key, self.value)

    def random_bytes(self, n: int) -> bytes:
        output = b""
        while len(output) < n:
            self.value = self._hmac(self.key, self.value)
            output += self.value

        self._update()
        return output[:n]

    def random_int(self, bits: int) -> int:
        byte_len = (bits + 7) // 8
        rnd = self.random_bytes(byte_len)
        return int.from_bytes(rnd, "big") & ((1 << bits) - 1)
