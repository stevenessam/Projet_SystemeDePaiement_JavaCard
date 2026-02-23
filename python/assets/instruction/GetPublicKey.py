from assets.Card import Card
from assets.Response import Response
from colorama import Fore, Style
from typing import Tuple
import rsa

class GetPublicKey:
    
    CODE: int = 0x07
    NEED_LOGGED: bool = True
    
    card: Card = None
    
    def init(self, card: Card) -> None:
        self.card = card
    
    def run(self, show=False) -> bool:
        
        if self.card.logged:
        
            response: Response = self.card.send_instruction(self.CODE)
            success: bool = response.success
            
            if success:
                public_key_data = response.readBytes()
                public_key = rsa.PublicKey(*self._deserialize_pair(public_key_data)[::-1])
                
                if show:
                    print(public_key)
                
                return public_key
            return success
        
        else:
            print(Fore.YELLOW + "Vous devez être connecté pour pouvoir signer une donnée.")
            print(Style.RESET_ALL)
            return False
        
    def execute(self):
        if not self.card.logged:
            return "ERROR", Fore.YELLOW + "Vous devez être connecté pour pouvoir signer une donnée."
        
        response: Response = self.card.send_instruction(self.CODE)
        success: bool = response.success
            
        if success:
            public_key_data = response.readBytes()
            public_key = rsa.PublicKey(*self._deserialize_pair(public_key_data)[::-1])

            return "SUCCESS", public_key
        
        return "ERROR", response.message
        
    def _deserialize_pair(self, data: bytes) -> Tuple[int, int]:
        len_1 = int.from_bytes(data[:2], "big")
        num_1 = int.from_bytes(data[2:2 + len_1], "big")
        len_2 = int.from_bytes(data[2 + len_1:2 + len_1 + 2], "big")
        num_2 = int.from_bytes(data[2 + len_1 + 2:2 + len_1 + 2 + len_2], "big")
        return num_1, num_2
