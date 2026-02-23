from colorama import Fore, Back, Style

import socket
import pickle

import sys
from assets.instruction.VerifyFile import VerifyFile
import hashlib

APPLET_AID = [0xA0, 0x40, 0x41, 0x42, 0x43, 0x44, 0x45, 0x46, 0x10, 0x01]

class VendingMachine:
    def __init__(self, verification_server_address):
        self.verification_server_address = verification_server_address

    def connect(self) -> socket:
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.connect(self.verification_server_address)
            reponse = pickle.loads(s.recv(1024))
            if reponse == "OK":
                print(Fore.GREEN + "Connexion au serveur réussie." + Style.RESET_ALL)
                return s
            else:
                print(Fore.RED + f"Erreur de connexion: {reponse}" + Style.RESET_ALL)
                return None
        except Exception as e:
            print(Fore.RED + f"Erreur de connexion: {e}" + Style.RESET_ALL)
            return None
        
    def sendApplet(self, s, applet):
        s.send(pickle.dumps({"type": "SELECT_APPLET", "applet": applet}))

    def sendPIN(self, s, pin) -> bool:
        try:
            print(Fore.YELLOW + "Envoi du code PIN..." + Style.RESET_ALL)
            s.send(pickle.dumps({"type": "PIN", "code": pin}))
            reponse = pickle.loads(s.recv(1024))
            
            errCode = reponse.get('errCode')
            msg = reponse.get('msg')
            
            if errCode == "SUCCESS":
                print(msg + Style.RESET_ALL)
                return True
            
            else:
                print(msg + Style.RESET_ALL)
                return False
            
        except Exception as e:
            print(Fore.RED + f"Erreur lors de l'envoi du PIN: {e}" + Style.RESET_ALL)
            return False
        
    def generate(self, content):
        return {
            "type": "TRANSACTION",
            "content": hashlib.sha256(content).digest()
        }
        
    def getPublicKey(self, s) -> str:
        print(Fore.BLUE + "Récupération de la clé publique de la carte..." + Style.RESET_ALL)
         
        s.send(pickle.dumps({ "type": "GET_PUBLIC_KEY" }))
        response = pickle.loads(s.recv(1024))
        
        errCode = response.get('errCode')
        msg = response.get('msg')
            
        if errCode == "SUCCESS":
            print(Fore.GREEN + "Clé publique récupérée!" + Style.RESET_ALL)
            return msg
            
        else:
            print(msg + Style.RESET_ALL)
                
        return None
    
    def getBankServerIpAddr(self, s):
        print(Fore.BLUE + "Récupération du serveur de la carte..." + Style.RESET_ALL)
        s.send(pickle.dumps({ "type": "GET_IP_ADDR" }))
        
        response = pickle.loads(s.recv(1024))
        
        errCode = response.get('errCode')
        msg = response.get('msg')
        
        if errCode == "SUCCESS":
            print("Serveur de la carte: " + Fore.CYAN + msg + Style.RESET_ALL)
            
        else:
            print(msg + Style.RESET_ALL)
    
    def disconnect(self, s) -> None:
        s.send(pickle.dumps({ "type": "DISCONNECT" }))

    def send(self, s, transaction):
        try:
            print(Fore.YELLOW + "Envoi de la transaction..." + Style.RESET_ALL)
            s.send(pickle.dumps(transaction))
            reponse = pickle.loads(s.recv(1024))
            
            errCode = reponse.get('errCode')
            msg = reponse.get('msg')
            
            if errCode == "SUCCESS":
                return msg
            
            else:
                print(msg + Style.RESET_ALL)
                
        except Exception as e:
            print(Fore.RED + f"Erreur lors de l'envoi de la transaction: {e}" + Style.RESET_ALL)
            
        return None

if __name__ == "__main__":
    
    if len(sys.argv) != 2:
        print('Usage: VendingMachine.py <filename>')
        exit()
        
    with open(sys.argv[1], "rb") as f:
        content = f.read()
    
    vendingMachine = VendingMachine(("localhost", 65432))

    socket_conn = vendingMachine.connect()
    if socket_conn:
        try:
            print(Fore.YELLOW + "Envoi de l'applet..." + Style.RESET_ALL)
            vendingMachine.sendApplet(socket_conn, APPLET_AID)
            
            while True:
                pin = list(map(int, input("CODE PIN: ")))
                res = vendingMachine.sendPIN(socket_conn, pin)
                
                if res:
                    break
                
            publicKey = vendingMachine.getPublicKey(socket_conn)
            
            if publicKey:
                vendingMachine.getBankServerIpAddr(socket_conn)
                transaction = vendingMachine.generate(content)
                
                sign = vendingMachine.send(socket_conn, transaction)
                
                if sign:
                    print(Fore.GREEN + "Signature de la transaction récupérée avec succès !!" + Style.RESET_ALL)
                        
                    verifyFile = VerifyFile()
                    success : bool = verifyFile.execute(content, sign, publicKey)
                    
                    if success:
                        print(Fore.GREEN + "Transaction vérifiée avec succès !!" + Style.RESET_ALL)
                        
                    else:
                        print(Fore.RED + "La transaction n'est pas correcte !!" + Style.RESET_ALL)
                        
        except Exception as error:
            print(error)

        finally:
            vendingMachine.disconnect(socket_conn)
            socket_conn.close()
            print(Fore.GREEN + "Connexion fermée." + Style.RESET_ALL)
