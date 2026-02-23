from assets.Card import Card
from assets.Response import Response
from typing import List

from colorama import Fore, Back, Style

class Login:
    
    CODE: int = 0x01
    NEED_LOGGED : bool = False
    
    card : Card = None
    
    nbTryRemaining : int = 0

    
    def init(self, card : Card) -> None:
        self.card = card
        
        self.nbTryRemaining = card.instructions.executeByName("GetNbTryRemaining")
    
    def run(self, show = False) -> bool:
        if not self.card.logged:
            pin = list(map(int, input("CODE PIN: ")))
            
            if self.nbTryRemaining == 0:
                print(Fore.RED + "Vous n'avez plus de tentative possible.")
                print(Style.RESET_ALL)
                return False
            
            response : Response = self.login(pin)
            
            if not response.success:
                self.nbTryRemaining -= 1
                
            else:
                self.card.logged = True
                print(Fore.GREEN + "CONNEXION REUSSITE AVEC SUCCES")
                print(Style.RESET_ALL)
            
            return True
        
        else:
            print(Fore.YELLOW + "Vous êtes déjà connecté.")
            print(Style.RESET_ALL)
            return False
        
    def execute(self, pin):
        if not self.card.logged:
            if self.nbTryRemaining == 0:
                return "ERROR", Fore.RED + "Vous n'avez plus de tentative possible."
            
            response : Response = self.login(pin)
            if not response.success:
                self.nbTryRemaining -= 1
                return "ERROR", response.message
                
            else:
                self.card.logged = True
                return "SUCCESS", Fore.GREEN + "CONNEXION REUSSITE AVEC SUCCES"
        
        else:
            return "ERROR", Fore.YELLOW + "Vous êtes déjà connecté."
        
    
    def login(self, password : List[int]) -> Response:
        response : Response = self.card.send_instruction(self.CODE, password)            
        return response