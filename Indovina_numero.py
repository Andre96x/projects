import random
print("-----BENVENUTO-----")

print("In questo gioco avrai 6 tentativi per indovinare un numero casuale compreso tra 1 e 100... \n")

print("Ogni qualvolta sbaglierai, avrai un indizio sul numero da indovinare... \n")

print("Buona fortuna... \n")

var = random.randint(1, 101)
tentativi = 6
while tentativi > 0:
    print(f"Tentativo numero {tentativi} \n")
    scelta = input("Inserisci...")
    if scelta == var:
        print("Complimenti hai indovinato!")
        break
    else:
        print("Numero errato! Riprova \n")
        if int(scelta) < var and tentativi > 1:
            print("Il numero che hai inserito è troppo piccolo!")
        else:
            print("Il numero che hai inserito è troppo grande!")
        tentativi -=1

    if tentativi == 0:
        print(f"Hai perso. Il numero da indovinare era: {var} ")