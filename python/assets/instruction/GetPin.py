from assets.Card import Card
from assets.Response import Response
from colorama import Fore, Back, Style

class GetPin:
    
    CODE: int = 0x04
    NEED_LOGGED : bool = True
    
    card : Card = None
    
    def init(self, card : Card) -> None:
        self.card = card
    
    def run(self, show = False) -> str:
        if self.card.logged:
            response : Response = self.card.send_instruction(self.CODE)
            
            pin = response.readDigit()
                
            if show:
                print(f"CODE PIN: {Fore.YELLOW}{pin}")
                print(Style.RESET_ALL)
                
            return pin
        
        else:
            print(Fore.YELLOW + "Vous devez être connecté pour voir votre code PIN.")
            print(Style.RESET_ALL)
            return False