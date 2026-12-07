# Controlli automatici dei notebook

I due notebook di addestramento (`Configurazione a due stadi.ipynb` e `Configurazione a 1 stadio.ipynb`) eseguono una serie di controlli automatici. Ogni controllo ha una soglia fissata nella configurazione e un esito, PASS o FAIL; il notebook continua anche in caso di FAIL e l'esito resta registrato nell'output. Questo file riporta gli esiti dell'esecuzione finale (configurazione `1e708ed17949`) così come compaiono nell'output dei notebook. Sono stati soltanto completati i nomi dei controlli troncati dalla visualizzazione, riscritti i dettagli dei controlli non superati come valore e soglia e tolti dai titoli i rimandi alle sezioni, che seguivano una numerazione precedente della tesi.

## Riepilogo

| Notebook | Controlli | Superati | Non superati |
|---|---:|---:|---:|
| due stadi | 202 | 197 | 5 |
| congiunta | 202 | 195 | 7 |

## Controlli non superati

Sono riportati tutti, con il loro significato.

| Notebook | Controllo | Dettaglio | Nota |
|---|---|---|---|
| due stadi | G6 (dominio intero): errore medio dei quantili | valore 0,0059 (soglia 0,005) | Il dominio intero (α fino a 0,37) non supera il G6: per questo la BiLSTM è vincolata alla regione α ≤ 0,30 (scelta fatta dopo questo risultato, documentata in VERIFICHE_PINN.md, §5). |
| due stadi | G6 (dominio intero): errore massimo dei quantili | valore 0,0217 (soglia 0,01) | Il dominio intero (α fino a 0,37) non supera il G6: per questo la BiLSTM è vincolata alla regione α ≤ 0,30 (scelta fatta dopo questo risultato, documentata in VERIFICHE_PINN.md, §5). |
| due stadi | G6 (regione): errore massimo dei quantili | valore 0,0108 (soglia 0,01) | Nella configurazione a due stadi una sola coppia su 40 supera la soglia di 0,01 (0,0108); l'errore medio (0,0044) è sotto la soglia di 0,005. |
| due stadi | G7: deviazione standard fra i 5 semi sotto la soglia | valore 0,00701 (soglia 0,005) | La NLL di validazione varia tra i semi più della soglia (0,00701 contro 0,005): per questo i risultati per seme sono riportati in tabelle/app_semi_*.csv. |
| due stadi | i nomi delle tracce sono non vuoti e unici in ogni figura | fig_4_4_timeline | Controllo sui grafici (nomi duplicati nella legenda della Fig. 4.4); non riguarda i risultati. |
| congiunta | G6 (dominio intero): errore medio dei quantili | valore 0,1794 (soglia 0,005) | PINN addestrata insieme alla BiLSTM: non approssima la soluzione dell'equazione (§4.3.6 della tesi). |
| congiunta | G6 (dominio intero): errore massimo dei quantili | valore 0,2397 (soglia 0,01) | PINN addestrata insieme alla BiLSTM: non approssima la soluzione dell'equazione (§4.3.6 della tesi). |
| congiunta | G6 (dominio intero): integrale = 1 | scarto massimo 0.0296 | PINN addestrata insieme alla BiLSTM: non approssima la soluzione dell'equazione (§4.3.6 della tesi). |
| congiunta | G6 (regione): errore medio dei quantili | valore 0,1736 (soglia 0,005) | PINN addestrata insieme alla BiLSTM: non approssima la soluzione dell'equazione (§4.3.6 della tesi). |
| congiunta | G6 (regione): errore massimo dei quantili | valore 0,2386 (soglia 0,01) | PINN addestrata insieme alla BiLSTM: non approssima la soluzione dell'equazione (§4.3.6 della tesi). |
| congiunta | G6 (regione): integrale = 1 su tutte le coppie | scarto massimo 0.0267 | PINN addestrata insieme alla BiLSTM: non approssima la soluzione dell'equazione (§4.3.6 della tesi). |
| congiunta | NLL con FD = NLL con PINN (sfruttamento del surrogato) | differenza FD - PINN -0.00402 nat su 981 finestre | Nella configurazione congiunta la densità della PINN si discosta da quella del risolutore: la PINN addestrata insieme alla BiLSTM non è una soluzione dell'equazione (§4.3.6 della tesi). |

## Elenco completo: configurazione due stadi


### Parte 0 — Configurazione a due stadi (pipeline disgiunta), riproducibilità e controlli

| Controllo | Esito | Dettaglio |
|---|---|---|
| i semi fissati riproducono la stessa sequenza | PASS |  |
| l'impronta di CONFIG è stabile (12 caratteri) | PASS | 1e708ed17949 |
| il file dei dati esiste | PASS | sp500.csv |
| le righe iniziali scartate coprono la finestra nominale più lunga (MACD 26 + 9 - 1 = 34) | PASS | 34 righe |

### Parte 1 — Dati

| Controllo | Esito | Dettaglio |
|---|---|---|
| colonne attese | PASS |  |
| numero di righe | PASS | 6539 |
| prima e ultima data | PASS |  |
| date strettamente crescenti e senza duplicati | PASS |  |
| nessun valore mancante | PASS |  |
| prezzi e volumi positivi | PASS |  |
| massimo ≥ max(apertura, chiusura) e minimo ≤ min(...) | PASS |  |
| buchi oltre la soglia pari a quelli attesi (elencati) | PASS | 2001-09-17 |
| rendimenti finiti e in numero n - 1 | PASS | 6538 rendimenti |

### Parte 2 — Feature, scaler, finestre e divisione

| Controllo | Esito | Dettaglio |
|---|---|---|
| formule delle 13 feature = calcolo indipendente a cicli | PASS | scarto massimo 3.65e-12 su righe 30-599 |
| righe scartate = finestra nominale più lunga degli indicatori | PASS | 34 righe; peso iniziale 17.5% |
| RSI e slowk in [0, 100] | PASS |  |
| TRANGE_n ≥ 0 e semivar_ratio_20 in [0, 1] | PASS |  |
| nessun NaN o infinito dopo l'assestamento (feature) | PASS |  |
| nessun NaN o infinito in finestre e bersagli | PASS |  |
| tutte le feature scalate sono in [-taglio, taglio] | PASS | massimo /x/ = 5.000 |
| causalità delle feature (troncatura) | PASS |  |
| causalità dello scaler (troncatura) | PASS |  |
| il test di troncatura riconosce una feature non causale | PASS |  |
| ogni finestra coincide con le righe scalate t-59..t | PASS | 6386 finestre |
| il bersaglio è il rendimento del giorno dopo la finestra | PASS |  |
| la data del bersaglio segue l'ultima riga della finestra | PASS |  |
| bersagli distinti e in ordine cronologico | PASS |  |
| blocchi 70/15/15 sui rendimenti: conteggi attesi | PASS | {'addestramento': 4576, 'validazione': 981, 'test': 981} |
| date di confine dei blocchi | PASS | 2018-03-13 / 2022-02-02 |
| i blocchi sono contigui e in ordine cronologico | PASS |  |
| nessun bersaglio di validazione o test perso | PASS |  |
| finestre di addestramento = rendimenti di addestramento meno le righe iniziali non utilizzabili | PASS | 4424 = 4576 - 152 |
| ricalcolando da capo gli array sono identici bit a bit | PASS |  |
| il salvataggio e la rilettura riproducono gli array | PASS | finestre13.npz |

### Parte 3 — Modelli di riferimento

| Controllo | Esito | Dettaglio |
|---|---|---|
| EGARCH-skewt: la stima converge | PASS | flag 0 |
| EGARCH-skewt: parametri nel dominio ammissibile | PASS |  |
| EGARCH-skewt: stima sui soli 4576 rendimenti di addestramento | PASS | 4576 residui |
| EGARCH-skewt: ricorsione a mano = varianze della libreria (addestramento; intera serie dopo l'assestamento) | PASS | scarto relativo massimo 8.9e-16 / 8.9e-16 |
| GARCH-N: la stima converge | PASS | flag 0 |
| %pip install -r requisiti.txt | ... | ... |
| E/z/ della t asimmetrica: due integrazioni concordano | PASS | 0.76432139 vs 0.76432137 |
| 14ª feature: forma (n, 60, 14) e prime 13 colonne invariate | PASS | (6386, 60, 14) |
| 14ª feature: all'ultimo passo coincide con la scala del bersaglio | PASS | scarto massimo 5.3e-07 |
| 14ª feature: media 0 e deviazione standard 1 sull'addestramento | PASS |  |
| 14ª feature finita e in [-taglio, taglio] | PASS | 0 valori troncati su 6538 |

### Parte 4a — Risolutore alle differenze finite

| Controllo | Esito | Dettaglio |
|---|---|---|
| alfa = beta = 0: densità grezza = gaussiana esatta | PASS | errore massimo 4.8e-06 |
| alfa = beta = 0: densità standardizzata = N(0, 1) | PASS | errore massimo 4.9e-06 |
| la massa si conserva su tutte le coppie di collaudo | PASS | /massa - 1/ massimo 2.4e-13 |
| la densità non è negativa (entro la soglia) | PASS | minimo / massimo = 1.7e-248 |
| tutti i valori finiti | PASS |  |
| quantili stabili dimezzando passo e griglia | PASS | scarto massimo 6.0e-05 in z, coppia (0.005, 0.063639610307) |
| ordine di convergenza osservato (dimezzando dx e dt) | PASS | ordini 2.00, 2.00; errori 7.8e-05, 1.9e-05, 4.9e-06 |
| quantili invariati raddoppiando il dominio | PASS | scarto massimo 5.7e-04 in z, coppia (0.45, -0.65) |
| massa nell'ultima unità di bordo trascurabile | PASS | massimo 1.3e-06, coppia (0.45, -0.65) |
| gli spostamenti dei quantili diminuiscono con la varianza iniziale (coppie con alfa >= 0.05) | PASS | 25 coppie; ultimo spostamento massimo 1.9e-03 |
| condizione iniziale A 0.01 vs limite della delta: log-score | PASS | KL massimo 4.7e-05 nat |
| condizione iniziale A 0.01 vs limite della delta: quantili | PASS | dq massimo 1.9e-03 in z |
| sigma0 e mu0 (sei varianti): effetto sul log-score | PASS | KL massimo 1.0e-04 nat |

### Parte 5 — Il FP statico: stima di (α, β) sui residui di addestramento

| Controllo | Esito | Dettaglio |
|---|---|---|
| la stima usa solo i residui dell'addestramento | PASS | 4576 residui |
| forma FD con alfa = beta = 0 = normale esatta (nll medio) | PASS | scarto 7.2e-06 |
| le partenze convergono allo stesso minimo | PASS | scarto massimo dei nll 5.9e-11 |
| nessun punto della griglia batte il minimo trovato | PASS | griglia 1.3977722 vs minimo 1.3973527 |
| hessiana definita positiva (minimo isolato) | PASS | autovalori [0.0145 0.1766] |
| errore standard di alfa stabile rispetto al passo | PASS | variazione relativa 0.002 |
| tutti i residui cadono nel supporto della densità stimata | PASS |  |
| la stima non dipende dalla griglia (/d alfa/) | PASS | -0.0002 |
| la stima non dipende dalla condizione iniziale (/d alfa/) | PASS | +0.0032 |
| la stima non dipende dalla condizione iniziale (/d beta/) | PASS | -0.0041 |
| il dominio calcolato sta nel dominio verificato dal risolutore | PASS | [0.08; 0.37] |
| il dominio di beta calcolato sta nel dominio verificato dal risolutore | PASS | [-0.55; 0.1] |
| beta del FP statico dentro il dominio di beta della PINN con margine | PASS | beta -0.2492 in [-0.55; 0.1] |
| l'IC 99% di alfa sta nel dominio della PINN | PASS |  |
| beta del FP statico dentro il dominio di beta con margine | PASS | beta -0.2492 in [-0.65, 0.35] |
| beta del FP statico dentro il vincolo /beta/ <= fattore * 2 sqrt(alfa) | PASS | /beta/ 0.2492 <= 0.8892 |

### Parte 4b — PINN parametrica: definizione, controlli di base, G0 e G4

| Controllo | Esito | Dettaglio |
|---|---|---|
| il dominio di alfa coincide con quello del FP statico (Parte 5) | PASS | [0.08; 0.37] |
| il dominio di beta coincide con quello del FP statico (Parte 5) | PASS | [-0.55; 0.1] |
| caso esatto alfa = beta = 0, correzione nulla: residuo nullo | PASS | massimo 7.1e-15 |
| residuo per autograd = residuo con differenze finite | PASS | scarto massimo 3.0e-06 (residuo tipico 4.4e+01) |
| somma cumulata a matrice triangolare = cumsum | PASS |  |
| gaussiana esatta: (ln massa)^2 nullo | PASS | 4.4e-16 |
| coppie campionate dentro il dominio (vincolo su beta incluso) | PASS |  |
| quota di campioni presso gli estremi di beta almeno pari a quella prevista | PASS | quota entro il 10% dagli estremi 0.521 (minimo atteso 0.4) |
| le funzioni della PINN non citano dati di rendimento | PASS | [] |
| G0: due run da 200 iterazioni con lo stesso seme: pesi identici | PASS | scarto massimo 0.0e+00 |
| G0 (prova che il test può fallire): un seme diverso dà pesi diversi | PASS | scarto massimo 6.6e-01 |
| G4 (alfa 0.0, beta +0.0): Monte Carlo = FD (KS) | PASS | KS 9.63e-04 < 1.95e-03 |
| G4 (alfa 0.0, beta +0.0): errore di discretizzazione di Eulero | PASS | KS 1.00e-06 < 4.87e-04 |
| G4 (alfa 0.1, beta +0.0): Monte Carlo = FD (KS) | PASS | KS 7.65e-04 < 1.95e-03 |
| G4 (alfa 0.1, beta +0.0): errore di discretizzazione di Eulero | PASS | KS 6.10e-05 < 4.87e-04 |
| G4 (alfa 0.2, beta -0.5): Monte Carlo = FD (KS) | PASS | KS 9.24e-04 < 1.95e-03 |
| G4 (alfa 0.2, beta -0.5): errore di discretizzazione di Eulero | PASS | KS 1.54e-04 < 4.87e-04 |
| G4 (alfa 0.2, beta +0.3): Monte Carlo = FD (KS) | PASS | KS 8.97e-04 < 1.95e-03 |
| G4 (alfa 0.2, beta +0.3): errore di discretizzazione di Eulero | PASS | KS 1.02e-04 < 4.87e-04 |
| G4 (alfa 0.37, beta -0.6): Monte Carlo = FD (KS) | PASS | KS 9.23e-04 < 1.95e-03 |
| G4 (alfa 0.37, beta -0.6): errore di discretizzazione di Eulero | PASS | KS 1.51e-04 < 4.87e-04 |

### Parte 4c — Gate G3 e G6: addestramenti della PINN

| Controllo | Esito | Dettaglio |
|---|---|---|
| G6 (dominio intero): errore medio dei quantili | FAIL | valore 0,0059 (soglia 0,005) |
| G6 (dominio intero): errore massimo dei quantili | FAIL | valore 0,0217 (soglia 0,01) |
| G6 (dominio intero): integrale = 1 | PASS | scarto massimo 0.0006 |
| G6 (regione): errore medio dei quantili | PASS | 0.0044 < 0.005 |
| G6 (regione): errore massimo dei quantili | FAIL | valore 0,0108 (soglia 0,01) |
| G6 (regione): integrale = 1 su tutte le coppie | PASS | scarto massimo 0.0015 |
| G3 (0.0; 0.0): errore L2 relativo | PASS | 1.04e-05 |
| G3 (0.0; 0.0): quantili 1, 5, 50, 95, 99% | PASS | 2.42e-05 |
| G3 (0.0; 0.0): integrale = 1 | PASS | 0.99998 |
| G3 (0.2; -0.5): errore L2 relativo | PASS | 3.21e-03 |
| G3 (0.2; -0.5): quantili 1, 5, 50, 95, 99% | PASS | 9.03e-03 |
| G3 (0.2; -0.5): integrale = 1 | PASS | 1.00042 |
| le coppie del G6 sono nel dominio e distinte da quelle di sviluppo | PASS | 40 coppie |
| le coppie della regione sono nella regione e nuove | PASS | 40 coppie, alfa <= 0.3 |

### Parte 6 — Il modello condizionato: una BiLSTM produce (k, α, β)

| Controllo | Esito | Dettaglio |
|---|---|---|
| il blocco di test non è stato caricato | PASS |  |
| numero di finestre per blocco = quello della Parte 2 | PASS | 4424 / 981 |
| le scale sigma dei bersagli coincidono con la 14ª feature | PASS |  |
| la PINN è congelata (nessun parametro con gradiente) | PASS |  |
| quadratura sulla PINN = densità_rete (KL, 5 coppie) | PASS | KL massimo 6.8e-08 nat; scarto massimo di ln f per /z/<=4 4.8e-06 |
| alfa e beta restano nella regione per ingressi estremi | PASS | alfa in [0.080; 0.300], beta in [-0.550; 0.100] |
| epoca zero: uscite = (1, alfa_fp, beta_fp) | PASS | scarto 2.2e-08 |
| epoca zero: NLL di validazione (PINN) = NLL del FP statico (FD) | PASS | -3.30705 vs -3.30736 (scarto 3.1e-04 nat) |
| gaussiana a epoca zero: NLL = formula chiusa | PASS | -3.226807 vs -3.226807 |
| nessun punto fuori dominio a epoca zero (validazione) | PASS | 0 punti |
| stesso seme: pesi identici dopo 2 epoche | PASS | scarto massimo 0.0e+00 |
| seme diverso: pesi diversi (il test può fallire) | PASS | scarto massimo 4.7e-01 |
| partenza dallo stadio 0: pesi ricorrenti uguali, testa sul FP statico (uscite = FP statico a epoca zero) | PASS | scarto pesi 0.0e+00, scarto uscite 2.2e-08 |
| l'addestramento del proposto non altera i pesi della gaussiana | PASS |  |
| le uscite dipendono solo dalla finestra del giorno (permutando le finestre le uscite si permutano) | PASS |  |
| G7: NLL di validazione (seme 0) non peggiore del FP statico | PASS | -3.32876 vs FP statico -3.30736 (differenza -0... |
| G7: deviazione standard fra i 5 semi sotto la soglia | FAIL | valore 0,00701 (soglia 0,005) |
| NLL con FD = NLL con PINN (sfruttamento del surrogato) | PASS | differenza -0.00015 nat su 981 finestre |
| nessun punto fuori dominio (validazione, modelli con PINN | PASS | 0 punti |

### Parte 7 — Valutazione sul blocco di test

| Controllo | Esito | Dettaglio |
|---|---|---|
| griglia normale: quantili ed ES (in unità di z) = formule chiuse | PASS | errore massimo 5.3e-05 |
| griglia normale: CRPS = formula chiusa | PASS | errore massimo 2.0e-05 |
| griglia normale: PIT = Phi(z) e massa 1 | PASS | PIT 1.6e-06, massa 2.2e-16 |
| FZ0: valore atteso minimo nel (VaR, ES) vero (funzione propria) | PASS |  |
| Kupiec: x = n*tau da' LR = 0; x = 0 da' -2 n ln(1-tau) | PASS |  |
| Christoffersen: eccezioni isolate non rifiutano, a grappolo rifiutano | PASS | p isolate 0.653, p grappoli 0.0000 |
| semaforo a N = 250, p = 1%: verde 0-4, giallo 5-9, rosso da 10 | PASS |  |
| DM-HLN (h = 1) = t di Student ordinaria | PASS |  |
| Holm: esempio svolto a mano | PASS |  |
| bootstrap stazionario: frazione di salti = 1/blocco medio | PASS | 0.0998 contro 0.1000 |
| SPA: riconosce un'alternativa migliore e non rifiuta se sono tutte peggiori | PASS | p 0.0000 / 1.0000 |
| MCS: esclude il modello nettamente peggiore e conserva gli altri | PASS | insieme [0, 1, 2], p [0.454 0.454 1. 0. ] |
| backtest ES: Z2 = 1 - (1 - Z1) N / (T alfa) (identita' del lavoro) | PASS |  |
| backtest ES: livello sotto H0 vicino al 5 %, potenza alta se il rischio | PASS | H0 0.030; scala vera 1,3: 0.963; scala vera 0,... |
| griglia normale: quantili ed ES (in unità di z) = formule chiuse | PASS | errore massimo 5.3e-05 |
| griglia normale: CRPS = formula chiusa | PASS | errore massimo 2.0e-05 |
| griglia normale: PIT = Phi(z) e massa 1 | PASS | PIT 1.6e-06, massa 2.2e-16 |
| FZ0: valore atteso minimo nel (VaR, ES) vero (funzione propria) | PASS |  |
| Kupiec: x = n*tau da' LR = 0; x = 0 da' -2 n ln(1-tau) | PASS |  |
| Christoffersen: eccezioni isolate non rifiutano, a grappolo rifiutano | PASS | p isolate 0.653, p grappoli 0.0000 |
| semaforo a N = 250, p = 1%: verde 0-4, giallo 5-9, rosso da 10 | PASS |  |
| DM-HLN (h = 1) = t di Student ordinaria | PASS |  |
| Holm: esempio svolto a mano | PASS |  |
| bootstrap stazionario: frazione di salti = 1/blocco medio | PASS | 0.0998 contro 0.1000 |
| SPA: riconosce un'alternativa migliore e non rifiuta se sono tutte peggiori | PASS | p 0.0000 / 1.0000 |
| MCS: esclude il modello nettamente peggiore e conserva gli altri | PASS | insieme [0, 1, 2], p [0.454 0.454 1. 0. ] |
| backtest ES: Z2 = 1 - (1 - Z1) N / (T alfa) (identita' del lavoro) | PASS |  |
| backtest ES: livello sotto H0 vicino al 5 %, potenza alta se il rischio e' sottostimato, nessun rifiuto se... | PASS | H0 0.030; scala vera 1,3: 0.963; scala vera 0,7: 0.000 |
| il blocco di test non è ancora stato caricato | PASS |  |
| i 25 file dei pesi della Parte 6 sono presenti (5 varianti per 5 semi: proposto, gaussiana, gaussiana a 13... | PASS | 25 file |
| validazione: ll media dei riferimenti = Parte 3 | PASS |  |
| validazione: ll media del FP statico = NLL_FP (Parte 6) | PASS |  |
| validazione: NLL media delle reti = tab_semi (Parte 6) | PASS | scarto massimo 0.0e+00 |
| nessun valore mancante o non finito (tranne la FZ0 non definita) | PASS |  |
| validazione: massa sulla griglia = 1 entro la soglia | PASS | scarto massimo 3.0e-07 |
| validazione: log-densità dalla griglia = formula (/z/ < 5) | PASS | mediana dello scarto, massimo sui modelli: 1.0e-05 |
| validazione: vale e < v < 0 per ogni previsione (FZ0 definita) | PASS |  |
| massa della densità sulla griglia entro la soglia (tutti i modelli) | PASS | scarto massimo 3.1e-07 |
| log-densità dalla griglia = formula (/z/ < 5) | PASS |  |
| vale e < v < 0 per ogni previsione (FZ0 definita) | PASS |  |
| nessun punto fuori dominio (PINN, FP statico, griglia) | PASS | 0 punti |
| NLL con FD = NLL con PINN (sfruttamento del surrogato) | PASS | differenza FD - PINN +0.00005 nat su 981 finestre |

### Parte 8 — Lettura dei risultati del test: da dove viene il guadagno

| Controllo | Esito | Dettaglio |
|---|---|---|
| la serie delle differenze ha media = esito primario | PASS |  |

### Parte 8b — Analisi aggiuntive di coda, calibrazione e varianza (esplorative; sezioni 5.4.1 e 5.4.2)

| Controllo | Esito | Dettaglio |
|---|---|---|
| le previsioni estese riproducono quelle della Parte 7 (VaR, scarto massimo < 1e-4) | PASS | scarto massimo 0.0e+00 |
| PIT della coda destra = 1 - PIT della coda sinistra (scarto massimo < 1e-2) | PASS | scarto massimo 1.9e-15 |
| test su PIT uniformi simulati: tasso di rifiuto al 5 % fra 2 % e 9 % (400 campioni) | PASS | DE media 5.8 %, DE correlazione 4.0 %, KS 6.2 %, AD 8.0 %, Berkowitz 5.5 % |

### Parte 9 — Estensioni: motore generico, walk-forward

| Controllo | Esito | Dettaglio |
|---|---|---|
| stessi bersagli del test della Parte 7 | PASS | 981 giorni |
| modelli di riferimento = Parte 7 | PASS | scarto massimo 0.0e+00 |
| FP statico (coppia della Parte 5) = Parte 7 | PASS | scarto massimo 0.0e+00 |
| proposto, seme 0: ll medio = Parte 7 | PASS | differenza media +0.00e+00 nat |
| gauss, seme 0: ll medio = Parte 7 | PASS | differenza media +0.00e+00 nat |
| nessun fold usa dati futuri: addestramento e validazione terminano prima dell'inizio del test | PASS |  |
| la serie di ogni fold termina con il suo test (nessuna riga successiva) | PASS |  |
| i bersagli del test cadono dentro il fold | PASS |  |
| ogni seduta del fold ha un bersaglio (nessun bersaglio perso) | PASS | 2010-2011: 504, 2012-2013: 502, 2014-2015: 504, 2016-2017: 503, 2018-2019: 503, 2020-2021: 505, 2022-2023:... |
| nessun bersaglio ripetuto fra fold | PASS | 4024 bersagli |
| bersagli totali = sedute fra l'inizio del primo e la fine dell'ultimo fold | PASS | 4024 / 4024 |
| tutti i valori di log-verosimiglianza sono finiti | PASS |  |

### Parte 10 — Panel di 18 titoli e tre altre serie

| Controllo | Esito | Dettaglio |
|---|---|---|
| addestramento e validazione terminano prima dell'inizio del test | PASS |  |
| ogni seduta del test ha un bersaglio | PASS |  |
| la divisione segue la regola 70/15/15 sulla storia della serie | PASS |  |
| la serie pulita ha volume > 0 e massimo > minimo (ricontrollo sui file) | PASS |  |
| FP statico dentro la regione di validità (dopo la proiezione) | PASS |  |
| tutte le log-verosimiglianze sono finite | PASS |  |

### Parte 11 — Prove di robustezza

| Controllo | Esito | Dettaglio |
|---|---|---|
| tutte le varianti sono valutate sugli stessi bersagli del test principale | PASS | 981 giorni |
| righe scartate e finestra rispecchiano la variante | PASS |  |
| addestramento e validazione terminano prima del test | PASS |  |
| tutte le log-verosimiglianze sono finite | PASS |  |

### Parte G — Grafici (rieseguibile da sola)

| Controllo | Esito | Dettaglio |
|---|---|---|
| esiste il file di dati di ogni figura | PASS |  |
| tutte le figure sono state costruite | PASS | 15/15 |
| ogni figura è esportata in JSON e HTML | PASS |  |
| nessuna figura ha un secondo asse verticale sovrapposto | PASS |  |
| i nomi delle tracce sono non vuoti e unici in ogni figura | FAIL | fig_4_4_timeline |
| prova di non ricalcolo: il colore cambia solo nello STILE | PASS | ID_CONFIG 1e708ed17949; file di calcolo invariati: True |

## Elenco completo: configurazione congiunta


### Parte 0 — Configurazione a 1 stadio (pipeline congiunta), riproducibilità e controlli

| Controllo | Esito | Dettaglio |
|---|---|---|
| i semi fissati riproducono la stessa sequenza | PASS |  |
| l'impronta di CONFIG è stabile (12 caratteri) | PASS | 1e708ed17949 |
| il file dei dati esiste | PASS | sp500.csv |
| le righe iniziali scartate coprono la finestra nominale più lunga (MACD 26 + 9 - 1 = 34) | PASS | 34 righe |

### Parte 1 — Dati

| Controllo | Esito | Dettaglio |
|---|---|---|
| colonne attese | PASS |  |
| numero di righe | PASS | 6539 |
| prima e ultima data | PASS |  |
| date strettamente crescenti e senza duplicati | PASS |  |
| nessun valore mancante | PASS |  |
| prezzi e volumi positivi | PASS |  |
| massimo ≥ max(apertura, chiusura) e minimo ≤ min(...) | PASS |  |
| buchi oltre la soglia pari a quelli attesi (elencati) | PASS | 2001-09-17 |
| rendimenti finiti e in numero n - 1 | PASS | 6538 rendimenti |

### Parte 2 — Feature, scaler, finestre e divisione

| Controllo | Esito | Dettaglio |
|---|---|---|
| formule delle 13 feature = calcolo indipendente a cicli | PASS | scarto massimo 3.65e-12 su righe 30-599 |
| righe scartate = finestra nominale più lunga degli indicatori | PASS | 34 righe; peso iniziale 17.5% |
| RSI e slowk in [0, 100] | PASS |  |
| TRANGE_n ≥ 0 e semivar_ratio_20 in [0, 1] | PASS |  |
| nessun NaN o infinito dopo l'assestamento (feature) | PASS |  |
| nessun NaN o infinito in finestre e bersagli | PASS |  |
| tutte le feature scalate sono in [-taglio, taglio] | PASS | massimo /x/ = 5.000 |
| causalità delle feature (troncatura) | PASS |  |
| causalità dello scaler (troncatura) | PASS |  |
| il test di troncatura riconosce una feature non causale | PASS |  |
| ogni finestra coincide con le righe scalate t-59..t | PASS | 6386 finestre |
| il bersaglio è il rendimento del giorno dopo la finestra | PASS |  |
| la data del bersaglio segue l'ultima riga della finestra | PASS |  |
| bersagli distinti e in ordine cronologico | PASS |  |
| blocchi 70/15/15 sui rendimenti: conteggi attesi | PASS | {'addestramento': 4576, 'validazione': 981, 'test': 981} |
| date di confine dei blocchi | PASS | 2018-03-13 / 2022-02-02 |
| i blocchi sono contigui e in ordine cronologico | PASS |  |
| nessun bersaglio di validazione o test perso | PASS |  |
| finestre di addestramento = rendimenti di addestramento meno le righe iniziali non utilizzabili | PASS | 4424 = 4576 - 152 |
| ricalcolando da capo gli array sono identici bit a bit | PASS |  |
| il salvataggio e la rilettura riproducono gli array | PASS | finestre13.npz |

### Parte 3 — Modelli di riferimento

| Controllo | Esito | Dettaglio |
|---|---|---|
| EGARCH-skewt: la stima converge | PASS | flag 0 |
| EGARCH-skewt: parametri nel dominio ammissibile | PASS |  |
| EGARCH-skewt: stima sui soli 4576 rendimenti di addestramento | PASS | 4576 residui |
| EGARCH-skewt: ricorsione a mano = varianze della libreria (addestramento; intera serie dopo l'assestamento) | PASS | scarto relativo massimo 8.9e-16 / 8.9e-16 |
| GARCH-N: la stima converge | PASS | flag 0 |
| %pip install -r requisiti.txt | ... | ... |
| E/z/ della t asimmetrica: due integrazioni concordano | PASS | 0.76432139 vs 0.76432137 |
| 14ª feature: forma (n, 60, 14) e prime 13 colonne invariate | PASS | (6386, 60, 14) |
| 14ª feature: all'ultimo passo coincide con la scala del bersaglio | PASS | scarto massimo 5.3e-07 |
| 14ª feature: media 0 e deviazione standard 1 sull'addestramento | PASS |  |
| 14ª feature finita e in [-taglio, taglio] | PASS | 0 valori troncati su 6538 |

### Parte 4a — Risolutore alle differenze finite

| Controllo | Esito | Dettaglio |
|---|---|---|
| alfa = beta = 0: densità grezza = gaussiana esatta | PASS | errore massimo 4.8e-06 |
| alfa = beta = 0: densità standardizzata = N(0, 1) | PASS | errore massimo 4.9e-06 |
| la massa si conserva su tutte le coppie di collaudo | PASS | /massa - 1/ massimo 2.4e-13 |
| la densità non è negativa (entro la soglia) | PASS | minimo / massimo = 1.7e-248 |
| tutti i valori finiti | PASS |  |
| quantili stabili dimezzando passo e griglia | PASS | scarto massimo 6.0e-05 in z, coppia (0.005, 0.063639610307) |
| ordine di convergenza osservato (dimezzando dx e dt) | PASS | ordini 2.00, 2.00; errori 7.8e-05, 1.9e-05, 4.9e-06 |
| quantili invariati raddoppiando il dominio | PASS | scarto massimo 5.7e-04 in z, coppia (0.45, -0.65) |
| massa nell'ultima unità di bordo trascurabile | PASS | massimo 1.3e-06, coppia (0.45, -0.65) |
| gli spostamenti dei quantili diminuiscono con la varianza iniziale (coppie con alfa >= 0.05) | PASS | 25 coppie; ultimo spostamento massimo 1.9e-03 |
| condizione iniziale A 0.01 vs limite della delta: log-score | PASS | KL massimo 4.7e-05 nat |
| condizione iniziale A 0.01 vs limite della delta: quantili | PASS | dq massimo 1.9e-03 in z |
| sigma0 e mu0 (sei varianti): effetto sul log-score | PASS | KL massimo 1.0e-04 nat |

### Parte 5 — Il FP statico: stima di (α, β) sui residui di addestramento

| Controllo | Esito | Dettaglio |
|---|---|---|
| la stima usa solo i residui dell'addestramento | PASS | 4576 residui |
| forma FD con alfa = beta = 0 = normale esatta (nll medio) | PASS | scarto 7.2e-06 |
| le partenze convergono allo stesso minimo | PASS | scarto massimo dei nll 5.9e-11 |
| nessun punto della griglia batte il minimo trovato | PASS | griglia 1.3977722 vs minimo 1.3973527 |
| hessiana definita positiva (minimo isolato) | PASS | autovalori [0.0145 0.1766] |
| errore standard di alfa stabile rispetto al passo | PASS | variazione relativa 0.002 |
| tutti i residui cadono nel supporto della densità stimata | PASS |  |
| la stima non dipende dalla griglia (/d alfa/) | PASS | -0.0002 |
| la stima non dipende dalla condizione iniziale (/d alfa/) | PASS | +0.0032 |
| la stima non dipende dalla condizione iniziale (/d beta/) | PASS | -0.0041 |
| il dominio calcolato sta nel dominio verificato dal risolutore | PASS | [0.08; 0.37] |
| il dominio di beta calcolato sta nel dominio verificato dal risolutore | PASS | [-0.55; 0.1] |
| beta del FP statico dentro il dominio di beta della PINN con margine | PASS | beta -0.2492 in [-0.55; 0.1] |
| l'IC 99% di alfa sta nel dominio della PINN | PASS |  |
| beta del FP statico dentro il dominio di beta con margine | PASS | beta -0.2492 in [-0.65, 0.35] |
| beta del FP statico dentro il vincolo /beta/ <= fattore * 2 sqrt(alfa) | PASS | /beta/ 0.2492 <= 0.8892 |

### Parte 4b — PINN parametrica: definizione, controlli di base, G0 e G4

| Controllo | Esito | Dettaglio |
|---|---|---|
| il dominio di alfa coincide con quello del FP statico (Parte 5) | PASS | [0.08; 0.37] |
| il dominio di beta coincide con quello del FP statico (Parte 5) | PASS | [-0.55; 0.1] |
| caso esatto alfa = beta = 0, correzione nulla: residuo nullo | PASS | massimo 7.1e-15 |
| residuo per autograd = residuo con differenze finite | PASS | scarto massimo 3.0e-06 (residuo tipico 4.4e+01) |
| somma cumulata a matrice triangolare = cumsum | PASS |  |
| gaussiana esatta: (ln massa)^2 nullo | PASS | 4.4e-16 |
| coppie campionate dentro il dominio (vincolo su beta incluso) | PASS |  |
| quota di campioni presso gli estremi di beta almeno pari a quella prevista | PASS | quota entro il 10% dagli estremi 0.521 (minimo atteso 0.4) |
| le funzioni della PINN non citano dati di rendimento | PASS | [] |
| G0: due run da 200 iterazioni con lo stesso seme: pesi identici | PASS | scarto massimo 0.0e+00 |
| G0 (prova che il test può fallire): un seme diverso dà pesi diversi | PASS | scarto massimo 6.6e-01 |
| G4 (alfa 0.0, beta +0.0): Monte Carlo = FD (KS) | PASS | KS 9.63e-04 < 1.95e-03 |
| G4 (alfa 0.0, beta +0.0): errore di discretizzazione di Eulero | PASS | KS 1.00e-06 < 4.87e-04 |
| G4 (alfa 0.1, beta +0.0): Monte Carlo = FD (KS) | PASS | KS 7.65e-04 < 1.95e-03 |
| G4 (alfa 0.1, beta +0.0): errore di discretizzazione di Eulero | PASS | KS 6.10e-05 < 4.87e-04 |
| G4 (alfa 0.2, beta -0.5): Monte Carlo = FD (KS) | PASS | KS 9.24e-04 < 1.95e-03 |
| G4 (alfa 0.2, beta -0.5): errore di discretizzazione di Eulero | PASS | KS 1.54e-04 < 4.87e-04 |
| G4 (alfa 0.2, beta +0.3): Monte Carlo = FD (KS) | PASS | KS 8.97e-04 < 1.95e-03 |
| G4 (alfa 0.2, beta +0.3): errore di discretizzazione di Eulero | PASS | KS 1.02e-04 < 4.87e-04 |
| G4 (alfa 0.37, beta -0.6): Monte Carlo = FD (KS) | PASS | KS 9.23e-04 < 1.95e-03 |
| G4 (alfa 0.37, beta -0.6): errore di discretizzazione di Eulero | PASS | KS 1.51e-04 < 4.87e-04 |

### Parte 6 — Il modello condizionato: una BiLSTM produce (k, α, β)

| Controllo | Esito | Dettaglio |
|---|---|---|
| il blocco di test non è stato caricato | PASS |  |
| numero di finestre per blocco = quello della Parte 2 | PASS | 4424 / 981 |
| le scale sigma dei bersagli coincidono con la 14ª feature | PASS |  |
| pipeline congiunta: nessuna PINN pre-addestrata nel notebook (ogni modello ha la propria) | PASS |  |
| alfa e beta restano nella regione per ingressi estremi | PASS | alfa in [0.080; 0.300], beta in [-0.550; 0.100] |
| epoca zero: uscite = (1, alfa_fp, beta_fp) | PASS | scarto 2.2e-08 |
| epoca zero: PINN congiunta da pesi casuali, NLL di validazione finita | PASS | NLL -3.22681 (FP statico -3.30736: coincidenza non attesa) |
| gaussiana a epoca zero: NLL = formula chiusa | PASS | -3.226807 vs -3.226807 |
| stesso seme: pesi identici dopo 2 epoche | PASS | scarto massimo 0.0e+00 |
| seme diverso: pesi diversi (il test può fallire) | PASS | scarto massimo 6.1e-01 |
| la PINN congiunta viene addestrata (pesi diversi dall'inizializzazione) | PASS | scarto massimo 7.2e-02 |
| partenza dallo stadio 0: pesi ricorrenti uguali, testa sul FP statico (uscite = FP statico a epoca zero) | PASS | scarto pesi 0.0e+00, scarto uscite 2.2e-08 |
| l'addestramento del proposto non altera i pesi della gaussiana | PASS |  |
| le uscite dipendono solo dalla finestra del giorno (permutando le finestre le uscite si permutano) | PASS |  |
| G6 (dominio intero): errore medio dei quantili | FAIL | valore 0,1794 (soglia 0,005) |
| G6 (dominio intero): errore massimo dei quantili | FAIL | valore 0,2397 (soglia 0,01) |
| G6 (dominio intero): integrale = 1 | FAIL | scarto massimo 0.0296 |
| G6 (regione): errore medio dei quantili | FAIL | valore 0,1736 (soglia 0,005) |
| G6 (regione): errore massimo dei quantili | FAIL | valore 0,2386 (soglia 0,01) |
| G6 (regione): integrale = 1 su tutte le coppie | FAIL | scarto massimo 0.0267 |
| G3 (0.0; 0.0): errore L2 relativo | PASS | 1.04e-05 |
| G3 (0.0; 0.0): quantili 1, 5, 50, 95, 99% | PASS | 2.42e-05 |
| G3 (0.0; 0.0): integrale = 1 | PASS | 0.99998 |
| G3 (0.2; -0.5): errore L2 relativo | PASS | 3.21e-03 |
| G3 (0.2; -0.5): quantili 1, 5, 50, 95, 99% | PASS | 9.03e-03 |
| G3 (0.2; -0.5): integrale = 1 | PASS | 1.00042 |
| le coppie del G6 sono nel dominio e distinte da quelle di sviluppo | PASS | 40 coppie |
| le coppie della regione sono nella regione e nuove | PASS | 40 coppie, alfa <= 0.3 |
| quadratura sulla PINN congiunta = densità_rete (KL, 5 coppie) | PASS | KL massimo 1.0e-07 nat; scarto massimo di ln f... |
| G7: NLL di validazione (seme 0) non peggiore del FP statico | PASS | -3.32623 vs FP statico -3.30736 (differenza -0... |
| G7: deviazione standard fra i 5 semi sotto la soglia | PASS | sd 0.00417 < 0.005 |
| NLL con FD = NLL con PINN (sfruttamento del surrogato) | PASS | differenza -0.00012 nat su 981 finestre |
| nessun punto fuori dominio (validazione, modelli con PINN | PASS | 0 punti |

### Parte 7 — Valutazione sul blocco di test

| Controllo | Esito | Dettaglio |
|---|---|---|
| griglia normale: quantili ed ES (in unità di z) = formule chiuse | PASS | errore massimo 5.3e-05 |
| griglia normale: CRPS = formula chiusa | PASS | errore massimo 2.0e-05 |
| griglia normale: PIT = Phi(z) e massa 1 | PASS | PIT 1.6e-06, massa 2.2e-16 |
| FZ0: valore atteso minimo nel (VaR, ES) vero (funzione propria) | PASS |  |
| Kupiec: x = n*tau da' LR = 0; x = 0 da' -2 n ln(1-tau) | PASS |  |
| Christoffersen: eccezioni isolate non rifiutano, a grappolo rifiutano | PASS | p isolate 0.653, p grappoli 0.0000 |
| semaforo a N = 250, p = 1%: verde 0-4, giallo 5-9, rosso da 10 | PASS |  |
| DM-HLN (h = 1) = t di Student ordinaria | PASS |  |
| Holm: esempio svolto a mano | PASS |  |
| bootstrap stazionario: frazione di salti = 1/blocco medio | PASS | 0.0998 contro 0.1000 |
| SPA: riconosce un'alternativa migliore e non rifiuta se sono tutte peggiori | PASS | p 0.0000 / 1.0000 |
| MCS: esclude il modello nettamente peggiore e conserva gli altri | PASS | insieme [0, 1, 2], p [0.454 0.454 1. 0. ] |
| backtest ES: Z2 = 1 - (1 - Z1) N / (T alfa) (identita' del lavoro) | PASS |  |
| backtest ES: livello sotto H0 vicino al 5 %, potenza alta se il rischio | PASS | H0 0.030; scala vera 1,3: 0.963; scala vera 0,... |
| griglia normale: quantili ed ES (in unità di z) = formule chiuse | PASS | errore massimo 5.3e-05 |
| griglia normale: CRPS = formula chiusa | PASS | errore massimo 2.0e-05 |
| griglia normale: PIT = Phi(z) e massa 1 | PASS | PIT 1.6e-06, massa 2.2e-16 |
| FZ0: valore atteso minimo nel (VaR, ES) vero (funzione propria) | PASS |  |
| Kupiec: x = n*tau da' LR = 0; x = 0 da' -2 n ln(1-tau) | PASS |  |
| Christoffersen: eccezioni isolate non rifiutano, a grappolo rifiutano | PASS | p isolate 0.653, p grappoli 0.0000 |
| semaforo a N = 250, p = 1%: verde 0-4, giallo 5-9, rosso da 10 | PASS |  |
| DM-HLN (h = 1) = t di Student ordinaria | PASS |  |
| Holm: esempio svolto a mano | PASS |  |
| bootstrap stazionario: frazione di salti = 1/blocco medio | PASS | 0.0998 contro 0.1000 |
| SPA: riconosce un'alternativa migliore e non rifiuta se sono tutte peggiori | PASS | p 0.0000 / 1.0000 |
| MCS: esclude il modello nettamente peggiore e conserva gli altri | PASS | insieme [0, 1, 2], p [0.454 0.454 1. 0. ] |
| backtest ES: Z2 = 1 - (1 - Z1) N / (T alfa) (identita' del lavoro) | PASS |  |
| backtest ES: livello sotto H0 vicino al 5 %, potenza alta se il rischio e' sottostimato, nessun rifiuto se... | PASS | H0 0.030; scala vera 1,3: 0.963; scala vera 0,7: 0.000 |
| il blocco di test non è ancora stato caricato | PASS |  |
| i 25 file dei pesi della Parte 6 sono presenti (5 varianti per 5 semi: proposto, gaussiana, gaussiana a 13... | PASS | 25 file |
| validazione: ll media dei riferimenti = Parte 3 | PASS |  |
| validazione: ll media del FP statico = NLL_FP (Parte 6) | PASS |  |
| validazione: NLL media delle reti = tab_semi (Parte 6) | PASS | scarto massimo 0.0e+00 |
| nessun valore mancante o non finito (tranne la FZ0 non definita) | PASS |  |
| validazione: massa sulla griglia = 1 entro la soglia | PASS | scarto massimo 2.2e-07 |
| validazione: log-densità dalla griglia = formula (/z/ < 5) | PASS | mediana dello scarto, massimo sui modelli: 1.0e-05 |
| validazione: vale e < v < 0 per ogni previsione (FZ0 definita) | PASS |  |
| massa della densità sulla griglia entro la soglia (tutti i modelli) | PASS | scarto massimo 2.3e-07 |
| log-densità dalla griglia = formula (/z/ < 5) | PASS |  |
| vale e < v < 0 per ogni previsione (FZ0 definita) | PASS |  |
| nessun punto fuori dominio (PINN, FP statico, griglia) | PASS | 0 punti |
| NLL con FD = NLL con PINN (sfruttamento del surrogato) | FAIL | differenza FD - PINN -0.00402 nat su 981 finestre |

### Parte 8 — Lettura dei risultati del test: da dove viene il guadagno

| Controllo | Esito | Dettaglio |
|---|---|---|
| la serie delle differenze ha media = esito primario | PASS |  |

### Parte 8b — Analisi aggiuntive di coda, calibrazione e varianza (esplorative; sezioni 5.4.1 e 5.4.2)

| Controllo | Esito | Dettaglio |
|---|---|---|
| le previsioni estese riproducono quelle della Parte 7 (VaR, scarto massimo < 1e-4) | PASS | scarto massimo 0.0e+00 |
| PIT della coda destra = 1 - PIT della coda sinistra (scarto massimo < 1e-2) | PASS | scarto massimo 1.8e-15 |
| test su PIT uniformi simulati: tasso di rifiuto al 5 % fra 2 % e 9 % (400 campioni) | PASS | DE media 5.8 %, DE correlazione 4.0 %, KS 6.2 %, AD 8.0 %, Berkowitz 5.5 % |

### Parte 9 — Estensioni: motore generico, walk-forward

| Controllo | Esito | Dettaglio |
|---|---|---|
| stessi bersagli del test della Parte 7 | PASS | 981 giorni |
| modelli di riferimento = Parte 7 | PASS | scarto massimo 0.0e+00 |
| FP statico (coppia della Parte 5) = Parte 7 | PASS | scarto massimo 0.0e+00 |
| proposto, seme 0: ll medio = Parte 7 | PASS | differenza media +0.00e+00 nat |
| gauss, seme 0: ll medio = Parte 7 | PASS | differenza media +0.00e+00 nat |
| nessun fold usa dati futuri: addestramento e validazione terminano prima dell'inizio del test | PASS |  |
| la serie di ogni fold termina con il suo test (nessuna riga successiva) | PASS |  |
| i bersagli del test cadono dentro il fold | PASS |  |
| ogni seduta del fold ha un bersaglio (nessun bersaglio perso) | PASS | 2010-2011: 504, 2012-2013: 502, 2014-2015: 504, 2016-2017: 503, 2018-2019: 503, 2020-2021: 505, 2022-2023:... |
| nessun bersaglio ripetuto fra fold | PASS | 4024 bersagli |
| bersagli totali = sedute fra l'inizio del primo e la fine dell'ultimo fold | PASS | 4024 / 4024 |
| tutti i valori di log-verosimiglianza sono finiti | PASS |  |

### Parte 10 — Panel di 18 titoli e tre altre serie

| Controllo | Esito | Dettaglio |
|---|---|---|
| addestramento e validazione terminano prima dell'inizio del test | PASS |  |
| ogni seduta del test ha un bersaglio | PASS |  |
| la divisione segue la regola 70/15/15 sulla storia della serie | PASS |  |
| la serie pulita ha volume > 0 e massimo > minimo (ricontrollo sui file) | PASS |  |
| FP statico dentro la regione di validità (dopo la proiezione) | PASS |  |
| tutte le log-verosimiglianze sono finite | PASS |  |

### Parte 11 — Prove di robustezza

| Controllo | Esito | Dettaglio |
|---|---|---|
| tutte le varianti sono valutate sugli stessi bersagli del test principale | PASS | 981 giorni |
| righe scartate e finestra rispecchiano la variante | PASS |  |
| addestramento e validazione terminano prima del test | PASS |  |
| tutte le log-verosimiglianze sono finite | PASS |  |

### Parte G — Grafici (rieseguibile da sola)

| Controllo | Esito | Dettaglio |
|---|---|---|
| esiste il file di dati di ogni figura | PASS |  |
| tutte le figure sono state costruite | PASS | 14/14 |
| ogni figura è esportata in JSON e HTML | PASS |  |
| nessuna figura ha un secondo asse verticale sovrapposto | PASS |  |
| i nomi delle tracce sono non vuoti e unici in ogni figura | PASS |  |
| prova di non ricalcolo: il colore cambia solo nello STILE | PASS | ID_CONFIG 1e708ed17949; file di calcolo invariati: True |
