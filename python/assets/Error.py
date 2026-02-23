from colorama import Fore, Back, Style

message = {
    0x67: {
        0x00: Fore.YELLOW + "Code pin n'a pas la bonne taille."
    },
    0x69: {
        0x82: Fore.YELLOW + "Les conditions de securité ne sont pas correct.",
        0x83: Fore.RED + "Methode d'authentification bloqué.",
        0x85: Fore.RED + "Problème d'autorisation rencontré."
    },
    0x6f: {
        0x00: Fore.RED + "La commande n'a pas pu être envoyé. (erreur systeme)"
    },
    0x99: {
        0x04: Fore.RED + "Il reste qu'une seule tentative."
    },
    0x9A: {
        0x04: Fore.RED + "Mauvais code PIN, encore deux tentatives."
    }
}

def getMessage(sw1 : int, sw2 : int) -> str:
    if sw1 in message:
        if sw2 in message[sw1]:
            return message[sw1][sw2]
        
    return Fore.YELLOW + f'Echec de l\'envoie de l\'instruction (sw1={hex(sw1)}; sw2={hex(sw2)})'