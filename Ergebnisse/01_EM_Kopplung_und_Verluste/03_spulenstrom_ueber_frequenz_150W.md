# 03 — Spulenstrom ueber der Frequenz bei 150 W Spulenleistung

**Bilddateien.** `Abbildungen_Arbeit/03_spulenstrom_ueber_frequenz_150W.png` und `.pdf` (schmal, kleine Schrift, fuer den Fliesstext der Arbeit) sowie `Abbildungen_Vortrag/03_spulenstrom_ueber_frequenz_150W.png` und `.pdf` (breiter, grosse Schrift, fuer 16:9-Folien). Inhaltlich identisch, nur anders gesetzt.

| Groesse | Wert |
|---|---|
| Thema-Ordner | `01_EM_Kopplung_und_Verluste` |
| Datengrundlage | `Tabellen/em_frequenzreihe_edelstahl_unterring_150W.txt` und `Tabellen/em_frequenzreihe_aluminium_unterring_150W.txt` |
| Modell / Rechnung | COMSOL, elektromagnetische Loesung, Geometrie v11. |
| Erzeugt mit | `RFN_plot_results.py` (liegt in `Documents/Python utilities/RFN_plot_results/`, ausserhalb des Repos), Funktion `abb03_spulenstrom()` |
| Frueherer Dateiname | `abb03_spulenstrom` |
| Stand der Daten | 07.11.2026 |

## Was zu sehen ist

Der Strom, den die Spule bei fester eingespeister Leistung fuehren muss,
faellt mit steigender Frequenz. Das ist die praktisch wichtigste Groesse fuer
die Hardware: die Erwaermung geht mit dem Quadrat des Stroms, und die
Stromtragfaehigkeit begrenzt den Betrieb am unteren Frequenzende.

## Achsen und Kurven

- x: Frequenz `f` in MHz, logarithmisch
- y: Spulenstrom `I_Spule` in A, **Effektivwert**
- blau, Kreise: Ist-Zustand, Edelstahl-Unterring
- rot, Quadrate: neues Design, Aluminium-Unterring

## Festgehaltene Groessen

| Groesse | Wert |
|---|---|
| Spulenleistung | `P_in` = 150 W |
| Referenzstrom der Feldloesung | `I_ref` = 5 A Amplitude |
| Rechenvorschrift | `I_Spule` = `I_ref` * sqrt(`P_ohm` / `P_met_ref`) |
| Geometrie | v11 |

## Wie es entstanden ist

Die Feldloesung wird bei einem Referenzstrom von 5 A Amplitude gerechnet
und liefert dort den Metallverlust `P_met_ref`. Weil das Modell linear ist,
skaliert der Strom mit der Wurzel aus dem Leistungsverhaeltnis. Die
Tabellen enthalten beide Werte, Amplitude und Effektivwert; aufgetragen ist
hier der Effektivwert.

## Einschraenkungen

> **Wichtig: die Ist-Zustand-Werte sind unbestaetigt.** `eta_k` und
> `P_met_ref` der Edelstahl-Reihe stammen aus einem frueheren Modellzustand
> und sind in der jetzigen Modelldatei nie nachgerechnet worden. Laut
> `rfn-sweep41-befund.md` war das Modell elektrisch durchgaengig in der
> Aluminium-Konfiguration. Die Zahlen sind nicht widerlegt, aber auch nicht
> belegt. Siehe Befund A4.

Amplitude und Effektivwert unterscheiden sich um Wurzel zwei. In den
Tabellen stehen beide Spalten (`I_spule_Aamp`, `I_spule_Aeff`); in den
Betriebskarten weiter hinten ist die **Amplitude** aufgetragen, hier der
Effektivwert. Beim Vergleichen auf die Achsenbeschriftung achten.

## Belege

Nach der Konvention in [`../BELEGE.md`](../BELEGE.md).

| Angabe | Beleg |
|---|---|
| Zahlenwerte | dieselben beiden Tabellen, Spalte `I_spule_Aeff` |
| Achsen, Farben, Kurvenauswahl | `RFN_plot_results.py`, Funktion `abb03_spulenstrom()` |
| Einordnung und Randbedingungen | Kopfzeile von `em_frequenzreihe_edelstahl_unterring_150W.txt` (Rechenvorschrift, `I_ref`) |
| Eigene Rechnung | keine |
