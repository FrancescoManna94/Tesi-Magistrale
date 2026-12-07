"""Scarica da Yahoo Finance le serie storiche usate dal notebook.

Uso personale: i dati restano soggetti ai termini di Yahoo Finance e non vanno ridistribuiti.
    python scarica_dati.py            # solo S&P 500 (sufficiente a rieseguire il notebook dalla cache)
    python scarica_dati.py --panel    # anche il panel di titoli e serie (serve solo a riaddestrare)
Un file già presente non viene mai sovrascritto: la serie scaricata è salvata come <nome>.nuovo.csv
e confrontata con l'originale.
"""
import argparse
import hashlib
from pathlib import Path

import pandas as pd

INIZIO, FINE = "2000-01-03", "2025-12-31"                       # estremi inclusi
COL = {"Open": "Apertura", "High": "Massimo", "Low": "Minimo", "Close": "Chiusura", "Volume": "Volume"}
SP500 = ("sp500.csv", "^GSPC", ["Chiusura", "Massimo", "Minimo", "Apertura", "Volume"])   # ordine del file originale
SHA_SP500 = "e889f98bfac66be58abb817d92b0d2deaabb9faeab70dd6d41bc7e2ee32b9a81"   # hash del file con fine riga normalizzati (\n)
ORDINE_PANEL = ["Apertura", "Massimo", "Minimo", "Chiusura", "Volume"]
# ponytail: i ticker del panel sono ipotesi (non annotati allora); si verificano col confronto stampato.
# UniCredit proveniva da Stooq (UCG.IT) e va scaricata a mano. Mediobanca è esclusa.
PANEL = {"Allianz": "ALV.DE", "Amazon": "AMZN", "ASML": "ASML.AS", "Enel": "ENEL.MI", "Eni": "ENI.MI",
         "Generali": "G.MI", "Intesa Sanpaolo": "ISP.MI", "Leonardo": "LDO.MI", "LVMH": "MC.PA",
         "Nestle": "NESN.SW", "Sanofi": "SAN.PA", "SAP": "SAP.DE", "Siemens": "SIE.DE", "Snam": "SRG.MI",
         "Telecom Italia": "TIT.MI", "TotalEnergies": "TTE.PA", "FTSE MIB": "FTSEMIB.MI",
         "Nasdaq 100": "^NDX", "Oro": "GC=F"}


def scarica(ticker, colonne):
    import yfinance as yf                                         # importato qui: serve solo per scaricare
    fine = (pd.Timestamp(FINE) + pd.Timedelta(days=1)).strftime("%Y-%m-%d")   # 'end' di Yahoo è esclusivo
    d = yf.Ticker(ticker).history(start=INIZIO, end=fine, auto_adjust=True)
    return formatta(d, colonne)


def formatta(d, colonne):
    """Colonne in italiano, data come YYYY-MM-DD, volume intero, ordine cronologico."""
    d = d.rename(columns=COL)[colonne].copy()
    d.index = pd.to_datetime(d.index).tz_localize(None).strftime("%Y-%m-%d")
    d["Volume"] = d["Volume"].round().astype("int64")
    return d.sort_index().rename_axis("Data")


def confronta(nuovo, percorso):
    """Differenza relativa massima per colonna rispetto al file originale, sulle date comuni."""
    vecchio = pd.read_csv(percorso, index_col="Data")
    comuni = nuovo.index.intersection(vecchio.index)
    print(f"  righe: scaricate {len(nuovo)}, originale {len(vecchio)}, date comuni {len(comuni)}")
    if len(comuni):
        rel = ((nuovo.loc[comuni] - vecchio.loc[comuni, nuovo.columns]).abs()
               / vecchio.loc[comuni, nuovo.columns].abs().replace(0, float("nan")))
        print("  differenza relativa massima:", {c: f"{rel[c].max():.2e}" for c in nuovo.columns})


def salva(nome, ticker, colonne, cartella):
    """Scarica una serie; se il file esiste lo lascia intatto e salva <nome>.nuovo.csv. Restituisce il file scritto."""
    cartella.mkdir(exist_ok=True)
    percorso = cartella / f"{nome}.csv"
    print(f"{nome} ({ticker})")
    d = scarica(ticker, colonne)
    if percorso.exists():
        scritto = percorso.with_suffix(".nuovo.csv")
        d.to_csv(scritto)
        print(f"  {percorso.name} esiste già: salvato {scritto.name}")
        confronta(d, percorso)
    else:
        scritto = percorso
        d.to_csv(scritto)
        print(f"  salvato {scritto}")
    return scritto


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--panel", action="store_true", help="scarica anche il panel (cartella panel/)")
    a = ap.parse_args()
    sha = hashlib.sha256(salva("sp500", SP500[1], SP500[2], Path(".")).read_bytes().replace(b"\r\n", b"\n")).hexdigest()
    print("  hash:", "identico al file usato nella tesi" if sha == SHA_SP500 else f"diverso da quello della tesi ({sha[:12]}…): controlla il confronto sopra")
    if a.panel:
        for nome, t in PANEL.items():
            salva(nome, t, ORDINE_PANEL, Path("panel"))
        print("UniCredit: scarica a mano da Stooq (UCG.IT) e adatta le intestazioni (Data, Apertura, Massimo, Minimo, Chiusura, Volume).")
