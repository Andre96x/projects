import time

def avvia_timer(minuti, secondi):
    totale_secondi = minuti * 60 + secondi

    while totale_secondi:
        mins, secs = divmod(totale_secondi, 60)
        timer = f"{mins:02d}:{secs:02d}"
        print(f"\r Tempo rimanente: {timer}", end="")
        time.sleep(1)
        totale_secondi -= 1

    print("\nTempo scaduto!")

if __name__ == "__main__":
    minuti = int(input("Inserisci i minuti: "))
    secondi = int(input("Inserisci i secondi: "))
    avvia_timer(minuti, secondi)