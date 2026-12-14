from config import *
import math

WOTS_HASH = 0
WOTS_PK = 1
TREE = 2
FORS_TREE = 3
FORS_ROOTS = 4
WOTS_PRF = 5
FORS_PRF = 6

n = 16
h = 66
d = 22
h_prime = 3
a = 6
k = 33
lgw = 4
m = 34
w = 2 ** lgw

len1 = (8*n + lgw - 1) // lgw
len2 = math.floor(math.log2(len1 * (w - 1)) / lgw) + 1
length = len1 + len2

class PK:
    seed: bytes  # n bytes
    root: bytes  # n bytes

class SK:
    seed: bytes  # n bytes
    prf: bytes   # n bytes
    pk: PK 


def base_2b(X: bytes, b: int, out_len: int) -> list[int]:
    in_ = 0
    bits = 0
    total = 0
    baseb = []

    for _ in range(out_len):
        while bits < b:
            total = (total << 8) + X[in_]
            in_ += 1
            bits += 8

        bits -= b
        baseb.append((total >> bits) % (2**b))

    return baseb