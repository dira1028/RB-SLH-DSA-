from config import *
from Crypto.Hash import SHAKE256

def H_msg(R: bytes, PK_seed: bytes, PK_root: bytes,
          M: bytes) -> bytes:
    shake = SHAKE256.new(data=R + PK_seed + PK_root + M)
    return shake.read(m)


def PRF(PK_seed: bytes, SK_seed: bytes,
        adrs: bytes) -> bytes:
    shake = SHAKE256.new(data=PK_seed + adrs + SK_seed)
    return shake.read(n)


def PRF_msg(SK_prf: bytes, opt_rand: bytes,
            M: bytes) -> bytes:
    shake = SHAKE256.new(data=SK_prf + opt_rand + M)
    return shake.read(n)


def F(PK_seed: bytes, adrs: bytes,
      M1: bytes) -> bytes:
    shake = SHAKE256.new(data=PK_seed + adrs + M1)
    return shake.read(n)


def H(PK_seed: bytes, adrs: bytes,
      M2: bytes) -> bytes:
    shake = SHAKE256.new(data=PK_seed + adrs + M2)
    return shake.read(n)


def T_l(PK_seed: bytes, adrs: bytes,
        M_l: bytes) -> bytes:
    shake = SHAKE256.new(data=PK_seed + adrs + M_l)
    return shake.read(n)