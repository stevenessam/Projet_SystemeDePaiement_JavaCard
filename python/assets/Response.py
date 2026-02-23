from smartcard.util import toHexString
from typing import List

class Response:
    
    success : bool = False
    message : str = ""
    data : List[int] = []
    
    def __init__(self, success : bool, data : List[int], message : str) -> None:
        self.success = success
        self.data = data
        self.message = message
        
    def hasData(self) -> bool:
        return len(self.data) > 0
    
    def readBytes(self) -> bytes:
        return bytes(self.data)
    
    def readString(self) -> str:
        return self.readBytes().decode('utf-8')
    
    def getHexString(self) -> str:
        return toHexString(self.data)
    
    def readDigit(self):
        return ''.join(str(byte) for byte in self.readBytes())
    
    def readShort(self) -> int:
        assert(len(self.data) == 2)
        return (self.data[0] << 8) + self.data[1]
    
    def readIPv4(self) -> str:
        assert(len(self.data) == 4)
        return str(self.data[0]) + "." + str(self.data[1]) + "." + str(self.data[2]) + "." + str(self.data[3])
    
    