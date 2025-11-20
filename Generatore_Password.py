#utilizzo della libreria random

import random

# Liste manuali
lettere_maiuscole = [
    'A','B','C','D','E','F','G','H','I','J','K','L','M',
    'N','O','P','Q','R','S','T','U','V','W','X','Y','Z'
]

lettere_minuscole = [
    'a','b','c','d','e','f','g','h','i','j','k','l','m',
    'n','o','p','q','r','s','t','u','v','w','x','y','z'
]

numeri = ['0','1','2','3','4','5','6','7','8','9']

caratteri_speciali = [
    '!','"','#','$','%','&',"'",'(',')','*','+',
    ',','-','.','/',':',';','<','=','>','?','@',
    '[','\\',']','^','_','`','{','|','}','~'
]

# Tutti i caratteri disponibili
tutti_caratteri = lettere_maiuscole + lettere_minuscole + numeri + caratteri_speciali

# Richiesta della lunghezza con controllo
while True:
    lunghezza_input = input("Inserisci la lunghezza della password (minimo 8): ")

    try:
        lunghezza = int(lunghezza_input)
        if lunghezza < 8:
            print("Errore: la password deve essere lunga almeno 8 caratteri.")
        else:
            break
    except ValueError:
        print("Errore: devi inserire un numero valido.")

# Generazione: almeno 1 maiuscola, 1 numero, 1 speciale
password = [
    random.choice(lettere_maiuscole),
    random.choice(numeri),
    random.choice(caratteri_speciali)
]

# Riempimento del resto della password
resto = lunghezza - len(password)
for _ in range(resto):
    password.append(random.choice(tutti_caratteri))

# Mischia i caratteri per non avere quelli obbligatori sempre all'inizio
random.shuffle(password)

# Unione dei caratteri in una stringa
password_finale = ''.join(password)

print("Password generata:", password_finale)