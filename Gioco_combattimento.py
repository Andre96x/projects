from abc import ABC, abstractmethod
import random


#----------- Classe Astratta ----------- 

class Soldato(ABC):
    
    def __init__(self, nome, attacco, difesa, salute):
        self._nome = nome
        self._attacco = attacco
        self._difesa = difesa
        self._salute = salute

# ---------- Getter -------------
    def get_nome(self):
        return self._nome
    
    def get_salute(self):
        return self._salute
    
    def get_attacco(self):
        return self._attacco
    
    def get_difesa_base(self):
        return self._difesa

#------------- Metodo abstract attacca() ------------
    @abstractmethod
    def attacca(self, avversario): pass

#------------- Metodi classe astratta -----------------
    def difenditi(self, danno): #metodo che distribuisce danno tra difesa e salute
        if self._difesa > 0:
            danno_difesa = danno * 0.2
            danno_salute = danno * 0.8
            self._difesa -= danno_difesa
            self._salute -= danno_salute
        else:
            self._salute -= danno

    def stato(self):
        print(f"{self._nome}, {self._salute}, {self.__class__.__name__}")

    def è_vivo(self):
        if self._salute > 0:
            print(f"Il soldato {self._nome} è vivo")
        else:
            print(f"Il soldato {self._nome} è morto")



# ------------ Classi -------------

class Cavaliere(Soldato):

    def __init__(self, nome):
        super().__init__(nome, salute=100, attacco=40, difesa=40)

    def attacca(self, avversario):
        danno = self._attacco
        if random.randint(1, 5) == 1:
            danno *= 2
            print(f"{self._nome} esegue un Attacco Critico!")

        print(f"{self._nome} attacca {avversario._nome} e infligge {danno} danni.")
        print(f"A {self._nome} rimane {self._salute} punti salute ")
        avversario.difenditi(danno)


class Arciere(Soldato):

    def __init__(self, nome):
        super().__init__(nome, attacco = 55, difesa=25, salute = 100)
    
    def attacca(self, avversario):
        danno = self._attacco
        avversario.difenditi(danno)
        print(f"{self._nome} attacca {avversario._nome} e infligge {danno} danni")
        print(f"A {self._nome} rimane {self._salute} punti salute ")


class Guaritore(Soldato):
    def __init__(self, nome):
        super().__init__(nome, attacco=30, difesa = 25, salute=100)
    
    def attacca(self, compagni):
        compagni_da_curare = []
        for k in compagni:
            if k._salute > 0 and k._salute <100:
                compagni_da_curare.append(k)
        
        if len(compagni_da_curare) == 0:
            print(f"Non ci sono compagni da curare, quindi curo me stesso!")
            self._salute += 5
            return
        compagno = random.choice(compagni_da_curare)
        compagno._salute  += 20
        print(f"{self._nome} ha curato {compagno._nome}")



class Mago(Soldato):
    def __init__(self, nome):
        super().__init__(nome, attacco = 25, difesa = 25 , salute = 100)


    @staticmethod
    def segno_random():
        return random.choice([1, -1])

    def attacca(self, avversario):
        probabilita = random.randint(1, 4)
        if probabilita == 1:
            print(f"Oh no! {self._nome} salta il turno!")
            return
        danno = self._attacco + (10* Mago.segno_random())
        avversario.difenditi(danno)
        print(f"{self._nome} attacca  {avversario._nome} e infligge {danno} danni")
        print(f"A {self._nome} rimane {self._salute} punti salute ")

def main():
    soldati_giocatore = []
    soldati_bot = []
    budget = 1000 
    # ---------- creazione lista soldati del giocatore ----------

    nome_giocatore = input("Inserisci il tuo nome: ")
    nome_bot = "IA7984645X"
    print(f"Bene! Oggi sfiderai il bot in una battaglia all'ultimo sangue!")

    numSoldati = int(input("Cavaliere = 250 monete, Arciere 150 monete, Guaritore 150 monete ,Mago 250 monete " \
    "\n Inserisci quanti soldati vuoi schierare (max budget: 1000 monete)"))

    for k in range(numSoldati):
        if budget < 150:
            print("Non hai abbastanza monete per creare altri soldati.")
            break

        nome = input(f"\nInserisci il nome del soldato: ")

        while True:
            tipo = input("Inserisci il tipo di soldato (cavaliere/arciere/guaritore/mago): ").lower()

            if tipo == "cavaliere":
                costo = 250
                if budget >= costo:
                    soldato = Cavaliere(nome)
                    budget -= costo
                    break
                else:
                    print("Monete insufficienti per creare un Cavaliere.")
            elif tipo == "arciere":
                costo = 150
                if budget >= costo:
                    soldato = Arciere(nome)
                    budget -= costo
                    break
                else:
                    print("Monete insufficienti per creare un Arciere.")
            elif tipo == "guaritore":
                costo = 150
                if budget >= costo:
                    soldato = Guaritore(nome)
                    budget -= costo
                    break
                else:
                    print("Monete insufficienti per creare un Guaritore.")
            elif tipo == "mago":
                costo = 250
                if budget >= costo:
                    soldato = Mago(nome)
                    budget -= costo
                    break
                else:
                    print("Monete insufficienti per creare un Mago.")
            else:
                print("Tipo di soldato inserito non valido.")

        soldati_giocatore.append(soldato)
        print(f"Soldato creato! Ti restano {budget} monete.")

    #------------ creazione lista soldati bot in modo casuale -----------
    tipi = [Cavaliere, Arciere, Guaritore, Mago]
    nomi_bot =["Sandro", "Il Macellaio","Stecchino","Fulvio","Chrome","Mozilla","Internet Explorer"]
    for x in range(numSoldati):
        tipo_scelto = random.choice(tipi)
        nome_scelto = random.choice(nomi_bot)
        soldato_bot = tipo_scelto(nome_scelto)
        soldati_bot.append(soldato_bot)
        #----------- visualizzazione schieramenti -------------
    print(f"Il giocatore {nome_giocatore} ha schierato il seguente esercito: ")
    for j in soldati_giocatore:
        print(f"{j._nome} {j.__class__.__name__}")

    print(f"Il bot {nome_bot} ha schierato il seguente esercito: ")
    for y in soldati_bot:
        print(f"{y._nome} {y.__class__.__name__}")

    combatti(soldati_giocatore, soldati_bot)


#---------- funzione che gestisce il combattimento tra i 2 eserciti ---------------
def combatti(soldati_giocatore, soldati_bot):
    turno = 1
    #---------- controllo sugli eserciti ----------------
    while len(soldati_giocatore) >0 and len(soldati_bot)> 0:
        print(f"Turno: {turno}")
        soldato_giocatore = soldati_giocatore[0]
        soldato_bot = soldati_bot[0]

        print(f"{soldato_giocatore._nome} - {soldato_giocatore.__class__.__name__} <---AFFRONTA---> {soldato_bot._nome} - {soldato_bot.__class__.__name__} ")

        if isinstance(soldato_giocatore, Cavaliere):
            soldato_giocatore.attacca(soldato_bot)
        elif isinstance(soldato_giocatore, Arciere):
            soldato_giocatore.attacca(soldato_bot)
        elif isinstance(soldato_giocatore, Guaritore):
            soldato_giocatore.attacca(soldati_giocatore)
        else:
            soldato_giocatore.attacca(soldato_bot)

        if soldato_bot._salute <=0:
            soldati_bot.pop(0)
            turno +=1
            continue

        if isinstance(soldato_bot, Cavaliere):
            soldato_bot.attacca(soldato_giocatore)
        elif isinstance(soldato_bot, Arciere):
            soldato_bot.attacca(soldato_giocatore)
        elif isinstance(soldato_bot, Guaritore):
            soldato_bot.attacca(soldati_bot)
        else:
            soldato_bot.attacca(soldato_giocatore)

        if soldato_giocatore._salute <= 0:
            soldati_giocatore.pop(0)
            turno +=1
            continue

    if len(soldati_giocatore) == 1 and len(soldati_bot) == 1:
        if isinstance(soldati_giocatore[0], Guaritore) and isinstance(soldati_bot[0], Guaritore):
            print(f"Sono rimasti solo guaritori, a questo punto si lancia una monetina per stabilire il vincitore!")
            risultato = random.choice(["Testa", "Croce"])
            print("Se esce TESTA vince il GIOCATORE - Se esce CROCE vince il BOT")
            if risultato == "Testa":
                print("----------- IL GIOCATORE HA VINTO ------------")
            else:
                print("---------- IL BOT HA VINTO ----------")


    if len(soldati_giocatore) > 0:
        print(f"Il giocatore ha vinto!")
    else:
        print("Il BOT ha vinto!")

    
if __name__ == "__main__":
    main()





    
