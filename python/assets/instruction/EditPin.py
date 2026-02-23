from assets.Card import Card
from assets.Response import Response
from colorama import Fore, Back, Style

class EditPin:
    
    CODE: int = 0x02
    NEED_LOGGED : bool = True
    
    card : Card = None
    
    def init(self, card : Card) -> None:
        self.card = card
    
    def run(self, show = False) -> bool:
        
        if self.card.logged:
            pin = list(map(int, input("NOUVEAU CODE PIN: ")))
            response : Response = self.card.send_instruction(self.CODE, pin)
            success : bool = response.success
            
            if success:
                print(Fore.GREEN + "Changement réussie, vous devez maintenant vous re-connecter (déconnexion auto).")
                self.card.logged = False
            
            return success
        
        else:
            print(Fore.YELLOW + "Vous devez être connecté pour pouvoir changer de code pin.")
            print(Style.RESET_ALL)
            return False