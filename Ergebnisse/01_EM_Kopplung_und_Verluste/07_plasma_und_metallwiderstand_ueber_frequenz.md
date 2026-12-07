# 07 — Plasma- und Metallwiderstand im Spulenkreis ueber der Frequenz

**Bilddateien.** `Abbildungen_Arbeit/07_plasma_und_metallwiderstand_ueber_frequenz.png` und `.pdf` (schmal, kleine Schrift, fuer den Fliesstext der Arbeit) sowie `Abbildungen_Vortrag/07_plasma_und_metallwiderstand_ueber_frequenz.png` und `.pdf` (breiter, grosse Schrift, fuer 16:9-Folien). Inhaltlich identisch, nur anders gesetzt.

| Groesse | Wert |
|---|---|
| Thema-Ordner | `01_EM_Kopplung_und_Verluste` |
| Datengrundlage | `Tabellen/leistungsbilanz_sweep_33_punkte.txt`, Zeilen mit `P_in` = 150 W |
| Modell / Rechnung | COMSOL `Spule_test_15_thermik.mph`, Studie 3, Lauf vom 06.11.2026 abends. Geometrie v11, Aluminium-Unterring. |
| Erzeugt mit | `RFN_plot_results.py` (liegt in `Documents/Python utilities/RFN_plot_results/`, ausserhalb des Repos), Funktion `abb13_widerstaende()` |
| Frueherer Dateiname | `abb13_widerstaende` |
| Stand der Daten | 10.11.2026 |

## Was zu sehen ist

Die Erklaerung dafuer, warum Verlust und Temperatur oberhalb des Optimums
wieder steigen. Beide Widerstaende sind auf denselben Spulenstrom bezogen.
`R_Plasma` beschreibt die eingekoppelte Leistung, `R_Metall` den ohmschen
Verlust. Unterhalb von etwa 13,56 MHz waechst `R_Plasma` schneller, oberhalb
`R_Metall` — ab dort kippt die Bilanz.

## Achsen und Kurven

- x: Frequenz `f` in MHz, logarithmisch
- y: Widerstand `R` in Ohm, logarithmisch
- blau, Kreise: `R_Plasma` = 2 * `P_plasma` / `I_amp`^2, eingekoppelt
- rot, Quadrate: `R_Metall` = 2 * `P_met_gesamt` / `I_amp`^2, verloren
- gepunktete graue Linie bei 13,56 MHz

## Festgehaltene Groessen

| Groesse | Wert |
|---|---|
| Konfiguration | neues Design, Aluminium-Unterring |
| Ausgewertet bei | `P_in` = 150 W |
| Stromabhaengigkeit | keine — beide Widerstaende sind per Definition auf I^2 normiert und damit stromunabhaengig |
| Bezugsstrom | Amplitude `I_amp`, nicht Effektivwert |
| Geometrie | v11 |

## Wie es entstanden ist

Nachrechnung aus den Leistungsspalten des Sweeps, keine eigene
Simulation. Die Linie bei 13,56 MHz ist von Hand gesetzt und markiert
naeherungsweise den Punkt, an dem die Steigungen sich kreuzen; sie ist
zugleich die unterste ISM-Frequenz.

## Einschraenkungen

Die 13,56-MHz-Linie ist eine Ablesung, kein berechneter Schnittpunkt.

## Belege

Nach der Konvention in [`../BELEGE.md`](../BELEGE.md).

| Angabe | Beleg |
|---|---|
| Zahlenwerte | `Tabellen/leistungsbilanz_sweep_33_punkte.txt`, Spalten `P_plasma_W`, `P_met_gesamt_W`, `I_spule_Aamp` |
| Achsen, Farben, Kurvenauswahl | `RFN_plot_results.py`, Funktion `abb13_widerstaende()` |
| Einordnung und Randbedingungen | keine ueber den Quelltext hinaus |
| Eigene Rechnung | keine; die 13,56-MHz-Linie ist im Quelltext fest eingetragen, nicht gerechnet |
