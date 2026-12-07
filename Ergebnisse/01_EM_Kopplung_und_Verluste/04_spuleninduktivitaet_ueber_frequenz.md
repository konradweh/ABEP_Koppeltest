# 04 — Spuleninduktivitaet ueber der Frequenz, Rueckgang durch den Skineffekt

**Bilddateien.** `Abbildungen_Arbeit/04_spuleninduktivitaet_ueber_frequenz.png` und `.pdf` (schmal, kleine Schrift, fuer den Fliesstext der Arbeit) sowie `Abbildungen_Vortrag/04_spuleninduktivitaet_ueber_frequenz.png` und `.pdf` (breiter, grosse Schrift, fuer 16:9-Folien). Inhaltlich identisch, nur anders gesetzt.

| Groesse | Wert |
|---|---|
| Thema-Ordner | `01_EM_Kopplung_und_Verluste` |
| Datengrundlage | `Tabellen/em_frequenzreihe_edelstahl_unterring_150W.txt` |
| Modell / Rechnung | COMSOL, elektromagnetische Loesung, Geometrie v11, Ist-Zustand mit Edelstahl-Unterring. |
| Erzeugt mit | `RFN_plot_results.py` (liegt in `Documents/Python utilities/RFN_plot_results/`, ausserhalb des Repos), Funktion `abb04_induktivitaet()` |
| Frueherer Dateiname | `abb04_induktivitaet` |
| Stand der Daten | 07.11.2026 |

## Was zu sehen ist

Die Induktivitaet der Spule faellt ueber den gerechneten Frequenzbereich
von 1,489 auf 1,338 Mikrohenry, also um gut 10 Prozent. Ursache ist der
Skineffekt: mit steigender Frequenz draengt sich der Strom an die
Leiteroberflaeche, der innere Flussanteil faellt weg. Als zusammenfassenden
Kennwert fuehrt `modellkennwerte_und_validierung.txt` 1,47 uH.

Wofuer dieser Wert in der Auslegung gebraucht wird, steht in keiner der
vorliegenden Quellen. Die Gesamtzusammenfassung nennt die Generatoranpassung
als den Zweck, fuer den die EM-Zahlen gebraucht werden, bezieht das aber auf
den Spulenwiderstand, nicht ausdruecklich auf `L`.

## Achsen und Kurven

- x: Frequenz `f` in MHz, logarithmisch
- y: Induktivitaet `L_Spule` in uH, Ausschnitt 1,30 bis 1,52 uH
- eine Kurve, blau, Kreise

## Festgehaltene Groessen

| Groesse | Wert |
|---|---|
| Konfiguration | Ist-Zustand, Edelstahl-Unterring |
| Geometrie | v11 |
| Leistung | ohne Einfluss — `L` folgt aus der linearen Feldloesung und steht deshalb bewusst nicht in der Bildfusszeile |

## Wie es entstanden ist

Aus der Modellimpedanz der Feldloesung. Nur der Ist-Zustand ist
aufgetragen; der Unterringwerkstoff aendert die Induktivitaet nicht
nennenswert.

## Einschraenkungen

> **Wichtig: die Ist-Zustand-Werte sind unbestaetigt.** `eta_k` und
> `P_met_ref` der Edelstahl-Reihe stammen aus einem frueheren Modellzustand
> und sind in der jetzigen Modelldatei nie nachgerechnet worden. Laut
> `rfn-sweep41-befund.md` war das Modell elektrisch durchgaengig in der
> Aluminium-Konfiguration. Die Zahlen sind nicht widerlegt, aber auch nicht
> belegt. Siehe Befund A4.

Die y-Achse ist auf 1,30 bis 1,52 uH beschnitten. Der Rueckgang sieht
dadurch dramatischer aus, als er ist — es sind gut 10 Prozent.

## Belege

Nach der Konvention in [`../BELEGE.md`](../BELEGE.md).

| Angabe | Beleg |
|---|---|
| Zahlenwerte | `Tabellen/em_frequenzreihe_edelstahl_unterring_150W.txt`, Spalte `L_spule_uH` |
| Achsen, Farben, Kurvenauswahl | `RFN_plot_results.py`, Funktion `abb04_induktivitaet()` |
| Einordnung und Randbedingungen | `Tabellen/modellkennwerte_und_validierung.txt` (Mittelwert 1,47 uH, Spanne 1,489 bis 1,338); `ABEP_Gesamtzusammenfassung.md`, Abschnitt *Spule bei 4 MHz* (V10 Alu 1,483 uH gegen V11 Stahl 1,4751 uH) |
| Eigene Rechnung | keine |
