from address import ADRS
from Crypto.Hash import SHAKE256

#임시선언
n=3
m=2
#임시선언 끝

#"seed: bytes"는 입력 인자를 bytes로만 받게



class PK:
    seed: bytes  # n bytes
    root: bytes  # n bytes

class SK:
    seed: bytes  # n bytes
    prf: bytes   # n bytes
    pk: PK 

def H(PK_seed, ADRS: bytes, M2: bytes, n: int = 32) -> bytes:
    shake = SHAKE256.new(PK_seed + ADRS + M2)
    return shake.read(n)

def H_msg(R,PK_seed,PK_root,M):
    shake = SHAKE256.new(R+PK_seed+PK_root+M)
    return shake.read(m)

def PRF(PK_seed,SK_seed,ADRS):
    shake = SHAKE256()


shake = SHAKE256.new(b"\x00" * 32)
print(shake.read(32))








# def base_2b(X : bytearray, b: int, out_len: int):
#     baseb=[]
#     baseb.append[3]
#     print(baseb)


