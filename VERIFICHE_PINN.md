# Verifiche sulla PINN e sul risolutore di riferimento

Questo documento completa il §4.3.6 della tesi («Verifica della soluzione della PINN»). Le sezioni 1–4 sono riportate anche nell'Appendice A della tesi; le sezioni 5–7 si trovano solo qui. Tutti i valori provengono dall'esecuzione finale (configurazione `1e708ed17949`); i dati completi sono nelle tabelle indicate e l'esito di ogni controllo è in `CONTROLLI.md`.

Salvo diversa indicazione, i valori si riferiscono al seme riportato nei risultati della tesi: seme 2 per la configurazione a due stadi, seme 1 per quella congiunta.

## 1. Il risolutore di riferimento

Il confronto tra PINN e soluzione numerica ha senso solo se il risolutore è a sua volta corretto. Il risolutore è uno schema ai volumi finiti sul dominio $s\in[-20;\,20]$, con $\Delta s = 0{,}01$, $\Delta h = 0{,}00125$ e flusso nullo ai bordi (`tabelle/app_pinn_specifica.csv`).

| Verifica | Risultato |
|---|---|
| Caso esatto $\alpha=\beta=0$ (soluzione gaussiana) | errore massimo $4{,}8\cdot10^{-6}$ |
| Conservazione della massa | scarto da 1 non superiore a $2{,}4\cdot10^{-13}$ |
| Densità non negativa | verificato |
| Ordine di convergenza, dimezzando $\Delta s$ e $\Delta h$ | 2,00 |
| Confronto con una simulazione Monte Carlo dell'equazione stocastica (5 coppie, controllo G4) | distanza di Kolmogorov–Smirnov $\le 9{,}6\cdot10^{-4}$ (soglia $1{,}95\cdot10^{-3}$) |
| Raddoppio del dominio | quantili variati al più di $5{,}7\cdot10^{-4}$ |
| Massa nell'ultima unità prima del bordo | $1{,}3\cdot10^{-6}$ |

Dettaglio: `tabelle/app_solutore_g4.csv`.

## 2. Condizione iniziale e parametri fissi

La densità iniziale è una gaussiana di varianza $0{,}01$ centrata in $s_0$, imposta per costruzione nella rete.

| Verifica | Risultato |
|---|---|
| Gaussiana di varianza 0,01 rispetto al limite di una massa concentrata in $s_0$ | KL massima $4{,}7\cdot10^{-5}$ nat; quantili spostati al più di $1{,}9\cdot10^{-3}$ |
| Sei varianti di $\sigma_0$ e $\mu_0$ | KL massima $1{,}0\cdot10^{-4}$ nat |

## 3. Correttezza del residuo

| Verifica | Risultato |
|---|---|
| Residuo calcolato con la differenziazione automatica rispetto alle differenze finite | scarto $3\cdot10^{-6}$ |
| Residuo nel caso esatto | $7\cdot10^{-15}$ |

## 4. Accuratezza della PINN (configurazione a due stadi)

Confronto con il risolutore su 40 coppie $(\alpha,\beta)$ della regione, non utilizzate in addestramento (controllo G6; `tabelle/app_pinn_g6.csv`, `tabelle/app_residuo_pinn_disgiunta.csv`).

| Misura | Valore | Soglia |
|---|---|---|
| Errore medio sui quantili | 0,0044 | 0,005 |
| Errore massimo sui quantili | 0,0108 | 0,01 (superata in 1 coppia su 40) |
| Scarto massimo della massa da 1 | 0,0015 | — |
| Residuo RMS relativo, media (massimo) | 0,68% (1,49%) | — |

L'errore sui quantili del G6 è, per ogni coppia, lo scarto massimo tra i quantili di livello 1%, 5%, 50%, 95% e 99% (entrambe le code), in unità del rendimento standardizzato. In `tabelle/app_pinn_g6.csv` la colonna `dq` usa invece i livelli 1%, 2,5%, 5% e 50% (coda sinistra e mediana): per questo la sua media è 0,0030 anziché 0,0044. Il massimo coincide (0,0108) perché la coppia peggiore, α = 0,09 e β = 0,10, ha l'errore massimo nella coda sinistra con entrambe le misure.

Sui 981 giorni del test (`tabelle/app_fedelta_pinn_disgiunta.csv`): lo scarto tra log-densità della PINN e del risolutore ha deviazione standard 0,0018, non supera mai 0,01 e $\Delta$ vale 0,0077 con la densità della PINN e 0,0076 con quella del risolutore.

## 5. Regione dei coefficienti

La PINN è addestrata su $\alpha\in[0{,}08;\,0{,}37]$. Su questo dominio il controllo G6 **non** è superato (errore medio sui quantili 0,0059, massimo 0,0217). La regione in cui la BiLSTM può collocare i coefficienti è stata quindi ristretta a $\alpha\in[0{,}08;\,0{,}30]$, $\beta\in[-0{,}55;\,0{,}10]$ con $|\beta|\le0{,}9\cdot2\sqrt\alpha$. Questa scelta è stata fatta **dopo** il risultato del G6 sul dominio intero.

Sul blocco di test i coefficienti prodotti dalla BiLSTM restano all'interno della regione: per il seme 2, $\alpha\in[0{,}223;\,0{,}273]$ e $\beta\in[-0{,}314;\,-0{,}199]$, senza giorni sul bordo. Un controllo con ingressi estremi conferma che le uscite non escono mai dalla regione.

## 6. Configurazione congiunta

Nella configurazione congiunta la PINN è addestrata insieme alla BiLSTM e il residuo dell'equazione agisce solo da regolarizzatore. La densità ottenuta non approssima la soluzione dell'equazione:

| Misura | Valore |
|---|---|
| Residuo RMS relativo, media (massimo), seme 1 | 3,54% (6,03%) |
| Giorni del test con scarto di log-densità > 0,01, seme 1 | 740 su 981 |
| Deviazione standard dello scarto di log-densità, seme 1 | 0,0256 |
| $\Delta$ con la densità della PINN / del risolutore, seme 1 | 0,0095 / 0,0090 |
| G6 sulla regione, eseguito nel notebook della configurazione congiunta (errore medio sui quantili) | 0,1736 (soglia 0,005) |

Dettaglio per tutti i semi: `tabelle/app_residuo_pinn_congiunta.csv`, `tabelle/app_fedelta_pinn_congiunta.csv`.

## 7. Stabilità rispetto al seme

La log-verosimiglianza di validazione varia tra i cinque semi più della soglia fissata a priori (controllo G7: deviazione standard 0,0070, soglia 0,005). Sul blocco di test:

| Configurazione | $\Delta$ minimo | $\Delta$ massimo | Media dei 5 semi | Seme riportato nella tesi |
|---|---|---|---|---|
| Due stadi | 0,0015 | 0,0118 | 0,0078 | 0,0077 (seme 2) |
| Congiunta | −0,0012 | 0,0095 | 0,0050 | 0,0095 (seme 1) |

Il seme riportato nella tesi è quello con la migliore log-verosimiglianza sul blocco di validazione. Dettaglio, con intervalli e p-value per seme: `tabelle/app_semi_*.csv`.
