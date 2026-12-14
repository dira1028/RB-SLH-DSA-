from config import *


class ADRS:
    def __init__(self):
        self.adrs = bytearray(32)

    def setLayerAddress(self, layer):
        self.adrs[0:4] = layer.to_bytes(4, 'big')

    def setTreeAddress(self, tree):
        self.adrs[4:12] = tree.to_bytes(8, 'big')

    def setTypeAndClear(self, type):
        self.adrs[12:16] = type.to_bytes(4, 'big')
        #주소의 하위 12 바이트를 0으로 초기화해야 함.
        self.adrs[16:32] = bytearray(16)  

    def setKeyPairAddress(self, keyPair):
        self.adrs[20:24]=keyPair.to_bytes(4, 'big')

    def setChainAddress(self,chain):
        self.adrs[24:28]=chain.to_bytes(4, 'big')

    def setTreeHeight(self,treeHeight):
        self.adrs[24:28]=treeHeight.to_bytes(4, 'big')

    def setHashAddress(self,hash):
        self.adrs[28:32]=hash.to_bytes(4, 'big')

    def getKeyPairAddress(self):
        return int.from_bytes(self.adrs[20:24], 'big')
        
    def getTreeIndex(self):
        return int.from_bytes(self.adrs[28:32], 'big')

    def copy(self):
        new_adrs = ADRS()
        new_adrs.adrs = self.adrs.copy()
        return new_adrs
        


if __name__ == "__main__":
    adrs = ADRS()
    adrs.setLayerAddress(1)
    adrs.setTreeAddress(123456789)
    adrs.setTypeAndClear(WOTS_HASH)
    adrs.setKeyPairAddress(42)
    adrs.setChainAddress(7)
    adrs.setTreeHeight(3)
    adrs.setHashAddress(15)

    print("Layer Address:", int.from_bytes(adrs.adrs[0:4], 'big'))
    print("Tree Address:", int.from_bytes(adrs.adrs[4:12], 'big'))
    print("Type:", int.from_bytes(adrs.adrs[12:16], 'big'))
    print("Key Pair Address:", adrs.getKeyPairAddress())
    print("Chain Address:", int.from_bytes(adrs.adrs[24:28], 'big'))
    print("Tree Height:", int.from_bytes(adrs.adrs[24:28], 'big'))
    print("Hash Address:", int.from_bytes(adrs.adrs[28:32], 'big'))















