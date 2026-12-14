from config import *


def chain(X: bytes, i: int, s: int, PK_seed: bytes, adrs: ADRS) -> bytes:
    tmp = X

    for j in range(i, i + s):
        adrs.setHashAddress(j)
        tmp = F(PK_seed, adrs.getAddress(), tmp)

    return tmp

def wots_pkgen(SK_seed: bytes, PK_seed: bytes, adrs: ADRS) -> bytes:
    tmp = []
    skADRS = adrs.copy(adrs)
    skADRS.setTypeAndClear(WOTS_PRF)
    skADRS.setKeyPairAddress(adrs.getKeyPairAddress())

    for i in range(length):
        skADRS.setChainAddress(i)
        sk = PRF(PK_seed, SK_seed, skADRS.getAddress())
        adrs.setChainAddress(i)
        tmp.append(chain(sk, 0, w - 1, PK_seed, adrs))
    wotspkADRS = adrs.copy(adrs)
    wotspkADRS.setTypeAndClear(WOTS_PK)
    wotspkADRS.setKeyPairAddress(adrs.getKeyPairAddress())
    pk = T_l(PK_seed, wotspkADRS.getAddress(), b''.join(tmp))