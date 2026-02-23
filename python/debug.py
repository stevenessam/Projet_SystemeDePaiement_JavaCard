from smartcard.pcsc.PCSCReader import PCSCReader
from smartcard.System import readers
from typing import List
from assets.Card import Card
from colorama import Fore, Back, Style
from assets.Instructions import Instructions

# Liste des lecteurs disponibles
r: List[PCSCReader] = readers()

if len(r) == 0:
    raise ConnectionError('Aucune carte n\'est connectée')

card : Card = Card(r[0])


instructions : Instructions = Instructions()
card.instructions = instructions

for instruction in instructions.values.values():
    instruction.init(card)
    
    
while True:
    
    print("\n--- Liste des instructions ---\n")
    
    sorted_instructions = sorted(instructions.values.values(), key=lambda x: x.CODE)
    
    if not card.logged:
        print(f"{Fore.GREEN}EXIT\t -> \t{Fore.YELLOW}0")
    
    # affiche les instructions
    for instruction in sorted_instructions:
        if instruction.NEED_LOGGED == card.logged:
            print(f"{Fore.GREEN}{instruction.__class__.__name__}\t -> \t{Fore.YELLOW}{instruction.CODE}")
            
    
    print(Style.RESET_ALL)
    
    try:
        try:
            inst = int(input("Numéro de l'instruction: "))
        except:
            print(Fore.YELLOW + f"L'instruction doit forcement être un nombre !!")
            print(Style.RESET_ALL)
            continue
            
        print('')
        
        if not card.logged and inst == 0:
            break
        
        success : bool = instructions.execute(inst, card)
        
        if not success:
            print(Fore.RED + f"L'instruction {inst} n'existe pas.")
            print(Style.RESET_ALL)
            
    except:
        print(Fore.RED + f"Une erreur est survenie")
        print(Style.RESET_ALL)