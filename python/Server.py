from smartcard.pcsc.PCSCReader import PCSCReader
from smartcard.System import readers
from typing import List
from assets.Card import Card
from colorama import Fore, Back, Style
from assets.Instructions import Instructions

import socket
import pickle

class Server:
    def __init__(self, host, port):
        self.host = host
        self.port = port

    def traiter_transaction(self, transaction):
        description = transaction.get("description")
        montant = transaction.get("montant")
        return f"Transaction vérifiée : {description} - {montant} EUR"

    def run(self):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.bind((self.host, self.port))
            s.listen()
            print(f"Serveur de vérification en attente sur {self.host}:{self.port}...")
            while True:
                conn, addr = s.accept()
                with conn:
                    print(f"Connexion établie avec {addr}")
                    
                    # Liste des lecteurs disponibles
                    r: List[PCSCReader] = readers()

                    if len(r) == 0:
                        conn.send(pickle.dumps("Aucune carte est branché"))
                    
                    else:
                        conn.send(pickle.dumps("OK"))
                        
                        card : Card = None
                        publicKey = None
                        
                        try:
                            while 1:
                                instruction = pickle.loads(conn.recv(16384))
                                
                                type = instruction.get('type')
                                
                                if type == "SELECT_APPLET":
                                    applet = instruction.get('applet')
                                    
                                    card = Card(r[0], applet)
                        
                                    instructions : Instructions = Instructions()
                                    card.instructions = instructions

                                    for instruction in instructions.values.values():
                                        instruction.init(card)
                                    
                                elif card != None:
                                    if type == "PIN":
                                        code = instruction.get('code')
                                    
                                        errCode, msg = card.instructions.values['Login'].execute(code)
                                        
                                        if errCode == 'SUCCESS':
                                            errCode2, msg2 = card.instructions.values['GetPublicKey'].execute()
                                            
                                            if errCode2 == "SUCCESS":
                                                publicKey = msg2
                                                print(publicKey)
                                        
                                        conn.send(pickle.dumps({"errCode": errCode, "msg": msg}))
                                        
                                    elif type == "GET_PUBLIC_KEY":
                                        errCode, msg = card.instructions.values['GetPublicKey'].execute()
                                        conn.send(pickle.dumps({"errCode": errCode, "msg": msg}))
                                        
                                    elif type == "GET_IP_ADDR":
                                        errCode, msg = card.instructions.values['GetServerIpAddr'].execute()
                                        conn.send(pickle.dumps({"errCode": errCode, "msg": msg}))
                                        
                                    elif type == "TRANSACTION":
                                        transaction = instruction.get('content')
                                        
                                        errCode, hash = card.instructions.values['SignData'].execute(transaction)
                                        
                                        conn.send(pickle.dumps({"errCode": errCode, "msg": hash}))
                                        
                                    elif type == "DISCONNECT":
                                        
                                        if card.logged:
                                            card.instructions.values['Logout'].execute()
                                            
                                        try:
                                            if card.connection:
                                                card.connection.disconnect()
                                                print(Fore.YELLOW + "Carte déconnectée avec succès." + Style.RESET_ALL)
                                            else:
                                                print(Fore.RED + "Aucune carte n'est connectée." + Style.RESET_ALL)
                                                
                                        except Exception as e:
                                            print(Fore.RED + f"Erreur lors de la déconnexion : {e}" + Style.RESET_ALL)
                                        
                                        break
                                    
                        except Exception as error:
                            print(error)

if __name__ == "__main__":
    serveur = Server("localhost", 65432)
    serveur.run()