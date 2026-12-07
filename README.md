# Previsione distribuzionale dei rendimenti dell'S&P 500 con un modello ibrido EGARCH–BiLSTM–PINN

Notebook della tesi di Laurea Magistrale in **Data Science per le Strategie Aziendali**
Autore: Francesco Mannarino
Il lavoro prevede la **distribuzione** dei rendimenti giornalieri dell'indice S&P 500. Un modello EGARCH fornisce la volatilità condizionata; una rete **BiLSTM** produce i coefficienti $(k, \alpha, \beta)$ di un'equazione di **Fokker–Planck**, la cui soluzione è approssimata da una **Physics-Informed Neural Network (PINN)** parametrica. La densità predittiva è confrontata con sette modelli di riferimento sul blocco di test.

## Contenuto del repository

| File o cartella | Descrizione |
|---|---|
| `Configurazione a due stadi.ipynb` | Addestramento e valutazione della configurazione **a due stadi** (PINN addestrata prima e poi congelata) |
| `Configurazione a 1 stadio.ipynb` | Addestramento e valutazione della configurazione **congiunta** (PINN e BiLSTM addestrate insieme) |
| `Previsione distribuzionale dei rendimenti dell'indice S&P 500 con un modello ibrido EGARCH–BiLSTM–PINN.ipynb` | Notebook di consegna: rilegge i risultati salvati e produce tabelle e figure dei Capitoli 4 e 5 senza riaddestrare |
| `scarica_dati.py` | Scarica da Yahoo Finance le serie storiche (2000-01-03 → 2025-12-31) |
| `requisiti.txt` | Dipendenze Python con versioni fissate |
| `VERIFICHE_PINN.md` | Verifiche complete sulla PINN e sul risolutore di riferimento (complemento del §4.3.6) |
| `CONTROLLI.md` | Esito di tutti i controlli automatici eseguiti dai notebook (404 controlli, compresi quelli non superati) |
| `tabelle/` | Tabelle di supporto ai risultati della tesi, in CSV (vedi sotto) |

## Ambiente di esecuzione

L'esecuzione finale è stata fatta in questo ambiente:

| Componente | Versione |
|---|---|
| Python | 3.12.10 |
| PyTorch | 2.7.1 (CUDA 11.8) |
| NumPy | 2.2.6 |
| pandas | 3.0.6 |
| SciPy | 1.18.1 |
| statsmodels | 0.15.0 |
| arch | 8.0.0 |
| Optuna | 5.0.0 |
| Sistema operativo | Windows 11 |
| GPU | NVIDIA GeForce GTX 1650 |

Su questa GPU un addestramento della configurazione congiunta richiede circa tre ore.

## Dati

I dati **non** sono inclusi nel repository: provengono da Yahoo Finance e restano soggetti ai suoi termini di utilizzo, quindi non possono essere ridistribuiti.

- **Serie principale:** S&P 500 (`^GSPC`), dal 3 gennaio 2000 al 31 dicembre 2025, 6539 sedute; colonne apertura, massimo, minimo, chiusura e volume.
- **Data del download:** 5 settembre 2026.
- **Panel (§4.6.4):** 17 titoli scelti tra i principali presenti nei portafogli titoli delle banche europee — Allianz, Amazon, ASML, Enel, Eni, Generali, Intesa Sanpaolo, Leonardo, LVMH, Nestlé, Sanofi, SAP, Siemens, Snam, Telecom Italia, TotalEnergies, UniCredit — più gli indici FTSE MIB e Nasdaq 100 e il prezzo dell'oro. La serie di UniCredit proviene da Stooq.

## Licenza e citazione

Codice rilasciato a scopo accademico. Se lo utilizzi, cita la tesi:

> Mannarino F., *Previsione distribuzionale dei rendimenti dell'S&P 500 con un modello ibrido EGARCH–BiLSTM–PINN*, Tesi di Laurea Magistrale in Data Science per le Strategie Aziendali, Università della Calabria.
