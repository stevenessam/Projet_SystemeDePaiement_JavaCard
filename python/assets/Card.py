from smartcard.pcsc.PCSCReader import PCSCReader
from assets.StatusWord import StatusWord
from assets.Response import Response
from assets.Error import getMessage
from typing import List

from colorama import Fore, Back, Style

CLA = 0x42
APPLET_AID = [0xA0, 0x40, 0x41, 0x42, 0x43, 0x44, 0x45, 0x46, 0x10, 0x01]

class Card:
    
    connection : PCSCReader = None
    instructions : object = None
    
    logged : bool = False
    
    def __init__(self, card : PCSCReader, applet: List[int] = APPLET_AID) -> None:
        self.connection = card.createConnection()
        self.connection.connect()
        
        self.createApplet(applet)
        self.selectApplet(applet)
        
    def send_instruction(self, instr, data=[], p1 = 0, p2 = 0, cla=CLA, length=0) -> Response:
        apdu : List[int] = [cla, instr, p1, p2]
        
        if len(data) > 0:
            apdu.append(len(data))
            apdu.extend(data)
            
        apdu.append(length)
        
        data, sw1, sw2 = self.connection.transmit(apdu)
        
        sw : StatusWord = StatusWord(sw1, sw2)
        
        success : bool = True
        
        # si des données doivent être lu
        if sw1 == 0x61: 
            print(Fore.BLUE + f"GET RESPONSE required: {sw2} bytes available.")
            print(Style.RESET_ALL)
            
            data, sw1, sw2 = self.connection.transmit([0x00, 0xC0, 0x00, 0x00, sw2]) # GET RESPONSE
            sw = StatusWord(sw1, sw2)
            
        message : str = ''
        
        if not sw.success():
            
            if sw1 == 0x6c: # si le packet attend une taille de retour on refait la commande avec la bonne taille
                return self.send_instruction(instr, data, p1, p2, cla, length=sw2)
            
            message = getMessage(sw1, sw2)
            print(message)
            print(Style.RESET_ALL)
            
            success = False
            
        return Response(success, data, message)
            
    def createApplet(self, applet) -> None:
        self.send_instruction(cla=0x80, instr=0xE8, data=applet)
        
    def selectApplet(self, applet) -> None:
        self.send_instruction(cla=0x00, instr=0xA4, p1=0x04, data=applet)