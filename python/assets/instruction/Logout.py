from assets.Card import Card
from assets.Response import Response
from typing import List

from colorama import Fore, Back, Style

class Logout:
    
    CODE: int = 0x03
    NEED_LOGGED : bool = True
    
    card : Card = None
    
    def init(self, card : Card) -> None:
        self.card = card
    
    def run(self, show = False) -> bool:
        
        if self.card.logged:
            response : Response = self.card.send_instruction(self.CODE)            
            success : bool = response.success
            
            if show:
                if success:
                    self.card.logged = False
                    print(Fore.GREEN + "DECONNEXION REUSSITE AVEC SUCCES")
                    print(Style.RESET_ALL)
                    
            return success
        
        else:
            print(Fore.YELLOW + "Vous devez être connecté pour pouvoir vous deconnecté.")
            print(Style.RESET_ALL)
            return False
        
    def execute(self) -> bool:
        response : Response = self.card.send_instruction(self.CODE)     
        return response.success