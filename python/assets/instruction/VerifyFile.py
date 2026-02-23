from assets.Card import Card
from assets.Response import Response
from colorama import Fore, Style
import rsa

class VerifyFile:
    
    CODE: int = 0x09
    NEED_LOGGED: bool = True
    
    card: Card = None
    
    def init(self, card: Card) -> None:
        self.card = card
    
    def retrieve_public_key(self):
        print(Fore.BLUE + "Récupération de la clé publique depuis la carte...")
        
        public_key = self.card.instructions.executeByName("GetPublicKey")

        print(Fore.GREEN + "Clé publique récupérée avec succès.")
        print(Style.RESET_ALL)
        return public_key
    
    def decrypt_file(self, rsa_key, filename: str) -> bool:
        try:
            filename = filename.split('.sign')[0]
            
            with open(filename, "rb") as file:
                data = file.read()
                
            with open(filename + ".sign", "rb") as file:
                signed_data = file.read()
            
            print(Fore.BLUE + "Déchiffrement du fichier signé...")
            type : str = rsa.verify(data, signed_data, rsa_key)
            if type:
                print(Style.RESET_ALL)
                print("Dechiffrement: " + Fore.GREEN + "Valid" + Style.RESET_ALL + "(" + Fore.BLUE + type + Style.RESET_ALL + ")")
            return True
        
        except FileNotFoundError:
            print(Fore.RED + f"Le fichier {filename} ou {filename}.sign est introuvable.")
            return False
    
    def run(self, show=False):
        if not self.card.logged:
            print(Fore.YELLOW + "Vous devez être connecté pour cette opération.")
            print(Style.RESET_ALL)
            return False
        
        rsa_key = self.retrieve_public_key()
        
        if not rsa_key:
            return False
        
        signed_file_path = input("Entrez le chemin du fichier signé : ")
        return self.decrypt_file(rsa_key, signed_file_path)
    
    def execute(self, content, sign, rsa_key) -> bool:
        if not rsa_key:
            return False
        
        try:
            print(Fore.BLUE + "Verification de la transaction en cours...")
            type : str = rsa.verify(content, sign, rsa_key)
            return True
        
        except:
            return False

