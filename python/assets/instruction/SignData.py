from assets.Card import Card
from assets.Response import Response
from colorama import Fore, Back, Style
import hashlib

class SignData:
    
    CODE: int = 0x06
    NEED_LOGGED : bool = True
    
    card : Card = None
    
    def init(self, card : Card) -> None:
        self.card = card
    
    def run(self, show = False) -> bool:
        
        if self.card.logged:
            filename : str = input("FICHIER A ENVOYER: ")
            
            with open(filename, "rb") as f:
                data = f.read()
                
            data = hashlib.sha256(data).digest()
            
            response : Response = self.card.send_instruction(self.CODE, data)
            success : bool = response.success
            
            if success:
                
                with open(filename + ".sign", "wb") as f:
                    f.write(response.readBytes())
                
                print(Fore.GREEN + f"Fiché signé avec succès ({filename}.sign)")
            
            return success
        
        else:
            print(Fore.YELLOW + "Vous devez être connecté pour pouvoir signer une donnée.")
            print(Style.RESET_ALL)
            return False
        
    def execute(self, content):
        
        if self.card.logged:
                
            # data = hashlib.sha256(content).digest()
            
            response : Response = self.card.send_instruction(self.CODE, content)
            success : bool = response.success
            
            if success:
                return "SUCCESS", response.readBytes()
            
            return "ERROR", response.message
        
        else:
           return "ERROR", Fore.YELLOW + "Vous devez être connecté pour pouvoir signer une donnée."
        