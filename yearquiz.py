# YEARQUIZ - Generatore di quiz in cui bisogna indovinare l'anno di un evento storico
# Le domande si basano sulla lista "eventi":
# - la chiave nome indica il nome dell'evento,
# - la chiave anno indica l'anno in cui si è svolto
#   (nella lista "eventi" sono presenti alcune battaglie storiche)
# La generazione casuale delle risposte errate si basa su un intervallo
#   di 50 anni prima e dopo l'anno corretto, modificabile attraverso
#   i valori delle variabili annoRandomMin e annoRandomMax.

import random

eventi = [
    {"nome": "la Battaglia di Sadowa", "anno": 1866},
    {"nome": "la Battaglia di El Alamein", "anno": 1942},
    {"nome": "la Battaglia di Vittorio Veneto", "anno": 1918},
    {"nome": "la Battaglia di Tannesberg", "anno": 1914},
    {"nome": "la Battaglia di Austerlitz", "anno": 1805},
    {"nome": "la Battaglia di Solferino", "anno": 1859},
    {"nome": "la Battaglia di Sedan", "anno": 1870},
    {"nome": "la Battaglia di Lipsia", "anno": 1813},
    {"nome": "la Battaglia delle Isole Midway", "anno": 1942},
    {"nome": "la Battaglia di Stalingrado", "anno": 1942},
    {"nome": "la Battaglia di Saratoga", "anno": 1777},
    {"nome": "la Battaglia di Valmy", "anno": 1892},
    {"nome": "la Battaglia di Caporetto", "anno": 1917},
    {"nome": "la Battaglia di Bouvines", "anno": 1214},
    {"nome": "la Battaglia dei Vespri Siciliani", "anno": 1282},
    {"nome": "la Battaglia di Waterloo", "anno": 1815},
]

def start():
    length = len(eventi)
    domanda = input("Vuoi partecipare al quiz? (y/n)\n")
    if domanda == "y":
        n = int(input(f"Quanti quiz vuoi fare? (max {length})\n"))
        if n < 1:
            raise ValueError("Il numero deve essere maggiore di 0")
        if n > length:
            raise ValueError(f"Il numero massimo è {length}")
        counter = 0
        for i in range(n):
            print(f"Domanda {i+1}")
            q = quiz(eventi)
            if q:
                counter = counter + 1
        print(f"Fine delle domande!\nRisposte corrette: {counter} su {n} domande\nGrazie di aver giocato!")

def quiz(eventi):
    # Dichiarazioni variabili
    batt = random.choice(eventi)
    nomeEvento = batt["nome"]
    annoEvento = batt["anno"]
    annoRandomMin = annoEvento - 50
    annoRandomMax = annoEvento + 50

    # Per evitare ripetizioni, rimuoviamo la battaglia in questione dalla lista
    eventi.remove(batt)

    # Generatore anni random
    risposte = []
    risposte.append(annoEvento)

    risposta1 = random.randint(annoRandomMin, annoRandomMax)
    while risposta1 == annoEvento:
        risposta1 = random.randint(annoRandomMin, annoRandomMax)
    risposte.append(risposta1)

    risposta2 = random.randint(annoRandomMin, annoRandomMax)
    while risposta2 == annoEvento or risposta2 == risposta1:
        risposta2 = random.randint(annoRandomMin, annoRandomMax)
    risposte.append(risposta2)

    risposta3 = random.randint(annoRandomMin, annoRandomMax)
    while risposta3 == annoEvento or risposta3 == risposta1 or risposta3 == risposta2:
        risposta3 = random.randint(annoRandomMin, annoRandomMax)
    risposte.append(risposta3)

    random.shuffle(risposte)
    rispostaCorrettaIndice = 0
    rispostaCorrettaLettera = ""
    for i in range(len(risposte)):
        if risposte[i] == annoEvento:
            rispostaCorrettaIndice = i
    if rispostaCorrettaIndice == 0:
        rispostaCorrettaLettera = "a"
    if rispostaCorrettaIndice == 1:
        rispostaCorrettaLettera = "b"
    if rispostaCorrettaIndice == 2:
        rispostaCorrettaLettera = "c"
    if rispostaCorrettaIndice == 3:
        rispostaCorrettaLettera = "d"
            
    
    # Presentazione quiz
    d = input(f"In che anno si è tenuto/a {nomeEvento}?\nA - {risposte[0]}\nB - {risposte[1]}\nC - {risposte[2]}\nD - {risposte[3]}\n")
    d = d.lower()
    if d != "a" and d != "b" and d != "c" and d != "d" and d != str(risposte[0]) and d != str(risposte[1]) and d != str(risposte[2]) and d!= str(risposte[3]):
        raise TypeError("Devi dare una risposta tra A, B, C, D oppure rispondere con uno degli anni presenti tra le opzioni")
    if d == rispostaCorrettaLettera or d == str(risposte[rispostaCorrettaIndice]):
        print("Risposta Esatta!!!\n")
        return True
    else:
        print(f"Risposta sbagliata! La risposta corretta era la {rispostaCorrettaLettera.upper()} - {annoEvento}\n")
        return False

if __name__ == "__main__":
    start()