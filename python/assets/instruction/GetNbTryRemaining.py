from assets.Card import Card
from assets.Response import Response
from colorama import Fore, Back, Style

class GetNbTryRemaining:
    
    CODE: int = 0x05
    NEED_LOGGED : bool = False
    
    card : Card = None
    
    def init(self, card : Card) -> None:
        self.card = card
    
    def run(self, show = False) -> int:
        response : Response = self.card.send_instruction(self.CODE)
             
        if show:
            print(f"Nombre de tentative restante: {Fore.YELLOW}{response.readShort()}")
            print(Style.RESET_ALL)
             
        return response.readShort()