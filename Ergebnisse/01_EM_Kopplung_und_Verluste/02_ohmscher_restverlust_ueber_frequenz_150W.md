# 02 — Ohmscher Restverlust ueber der Frequenz bei 150 W Spulenleistung

**Bilddateien.** `Abbildungen_Arbeit/02_ohmscher_restverlust_ueber_frequenz_150W.png` und `.pdf` (schmal, kleine Schrift, fuer den Fliesstext der Arbeit) sowie `Abbildungen_Vortrag/02_ohmscher_restverlust_ueber_frequenz_150W.png` und `.pdf` (breiter, grosse Schrift, fuer 16:9-Folien). Inhaltlich identisch, nur anders gesetzt.

| Groesse | Wert |
|---|---|
| Thema-Ordner | `01_EM_Kopplung_und_Verluste` |
| Datengrundlage | `Tabellen/em_frequenzreihe_edelstahl_unterring_150W.txt` und `Tabellen/em_frequenzreihe_aluminium_unterring_150W.txt` |
| Modell / Rechnung | COMSOL, elektromagnetische Loesung, Geometrie v11, dieselben acht Frequenzpunkte wie Abbildung 01. |
| Erzeugt mit | `RFN_plot_results.py` (liegt in `Documents/Python utilities/RFN_plot_results/`, ausserhalb des Repos), Funktion `abb02_restverlust()` |
| Frueherer Dateiname | `abb02_restverlust` |
| Stand der Daten | 07.11.2026 |

## Was zu sehen ist

Das eigentliche Auslegungsergebnis der EM-Rechnung. `P_ohm` ist die
Leistung, die nicht ins Plasma geht, sondern die Metallteile heizt. Die Kurve
hat ein Minimum: unterhalb davon koppelt das Plasma schlecht und der noetige
Strom treibt die Verluste hoch, oberhalb waechst der Skineffekt-Widerstand
schneller als der Gewinn an Kopplung. Das Optimum liegt im Ist-Zustand bei
15,1 MHz, im neuen Design bei 17,2 MHz.

## Achsen und Kurven

- x: Frequenz `f` in MHz, logarithmisch
- y: ohmscher Restverlust `P_ohm` in W
- blau, Kreise: Ist-Zustand, Edelstahl-Unterring; gepunktete blaue Linie bei 15,1 MHz
- rot, Quadrate: neues Design, Aluminium-Unterring; gepunktete rote Linie bei 17,2 MHz

## Festgehaltene Groessen

| Groesse | Wert |
|---|---|
| Spulenleistung | `P_in` = 150 W |
| Gas und Druck | Luft (79 % N2 / 21 % O2) bei 0,02 mbar. Die Plasmaleitfaehigkeit `sigma_p` ist kein freier Parameter, sondern gehoert zur jeweiligen Frequenz: zu jedem `f` der Reihe steht in der Datentabelle das zugehoerige `sigma_p`. |
| Rechenvorschrift | `P_ohm` = (1 - `eta_k`) * `P_in` |
| Geometrie | v11 |

## Wie es entstanden ist

Direkt aus `eta_k` der beiden Frequenzreihen. Die beiden
Optimumsfrequenzen 15,1 und 17,2 MHz sind im Plotskript als Zahlen
eingetragen, nicht aus den Daten gerechnet — sie stammen aus der numerischen
Auswertung der acht Punkte (siehe
`Tabellen/modellkennwerte_und_validierung.txt`, Zeile
`Optimum_P_ohm_Ist_MHz` = 15,1).

## Einschraenkungen

> **Wichtig: die Ist-Zustand-Werte sind unbestaetigt.** `eta_k` und
> `P_met_ref` der Edelstahl-Reihe stammen aus einem frueheren Modellzustand
> und sind in der jetzigen Modelldatei nie nachgerechnet worden. Laut
> `rfn-sweep41-befund.md` war das Modell elektrisch durchgaengig in der
> Aluminium-Konfiguration. Die Zahlen sind nicht widerlegt, aber auch nicht
> belegt. Siehe Befund A4.

Die acht Stuetzstellen sind grob. Das Minimum ist flach, die angegebene
Optimumsfrequenz hat entsprechend Spiel.

Zum Vergleich die geschlossene Form `omega_opt` = `nu_m`·sqrt((2−`alpha`)/`alpha`):

| Annahme | Optimum |
|---|---|
| `alpha` = 0,5 angenommen | 15,8 MHz |
| `alpha` = 0,465 **gemessen** | rund 16,6 MHz |
| numerisch aus den acht Punkten | 15,1 MHz |

Der gemessene Exponent stammt aus `rfn-sweep41-befund.md` und ist die
belastbarere Zahl — er ist eine Modellgroesse, keine Annahme. Alle drei
Werte liegen innerhalb der Unsicherheit von `nu_m`. Siehe Befund A8.

## Belege

Nach der Konvention in [`../BELEGE.md`](../BELEGE.md).

| Angabe | Beleg |
|---|---|
| Zahlenwerte | dieselben beiden Tabellen, Spalte `P_ohm_W` |
| Achsen, Farben, Kurvenauswahl | `RFN_plot_results.py`, Funktion `abb02_restverlust()` |
| Einordnung und Randbedingungen | `Projektdokumente/rfn-sweep41-befund.md` (Exponent 0,465, Optimum 16,6 MHz); `Tabellen/modellkennwerte_und_validierung.txt` (15,1 und 15,8 MHz) |
| Eigene Rechnung | die Gegenueberstellung der drei Optimumswerte in der Tabelle unter *Einschraenkungen* |
