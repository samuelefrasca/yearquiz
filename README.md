# YEARQUIZ

Generatore di quiz a risposta multipla in cui bisogna indovinare l'anno di un evento storico.

## Descrizione

YEARQUIZ seleziona casualmente un evento storico e propone quattro possibili anni come risposta, di cui uno corretto e tre generati casualmente.

Il giocatore può scegliere la risposta inserendo la **lettera dell'opzione** (`A`, `B`, `C`, `D`) oppure direttamente **l'anno**.

Gli eventi utilizzati dal quiz sono contenuti nella lista `eventi` e sono rappresentati tramite due informazioni:

- `nome` → nome dell'evento
- `anno` → anno in cui si è svolto l'evento

La lista contiene anche alcune battaglie storiche.

## Generazione delle risposte

L'anno corretto viene utilizzato come riferimento per generare tre risposte errate casuali.

Le risposte errate vengono generate in un intervallo di **50 anni prima e 50 anni dopo** l'anno corretto.

Ad esempio, se l'evento è avvenuto nel 1900, le risposte casuali verranno generate tra il 1850 e il 1950.

Il programma assicura inoltre che:

- nessuna risposta errata coincida con quella corretta;
- le tre risposte errate siano tutte diverse tra loro;
- le quattro opzioni vengano mescolate casualmente.

## Eventi

Per aggiungere un nuovo evento è sufficiente inserirlo nella lista `eventi`:

```python
{"nome": "Nome dell'evento", "anno": 2000}
```

## Requisiti

- Python 3.x
- Nessuna libreria esterna

Il progetto utilizza esclusivamente il modulo standard `random`.

## Avvio

Esegui il programma con:

```bash
python yearquiz.py
```

Il programma chiederà prima se si desidera partecipare al quiz e, in caso affermativo, il numero di domande da svolgere.