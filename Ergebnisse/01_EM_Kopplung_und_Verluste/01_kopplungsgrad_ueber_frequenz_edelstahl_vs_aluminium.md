# 01 — Kopplungsgrad ueber der Frequenz, Edelstahl- gegen Aluminium-Unterring

**Bilddateien.** `Abbildungen_Arbeit/01_kopplungsgrad_ueber_frequenz_edelstahl_vs_aluminium.png` und `.pdf` (schmal, kleine Schrift, fuer den Fliesstext der Arbeit) sowie `Abbildungen_Vortrag/01_kopplungsgrad_ueber_frequenz_edelstahl_vs_aluminium.png` und `.pdf` (breiter, grosse Schrift, fuer 16:9-Folien). Inhaltlich identisch, nur anders gesetzt.

| Groesse | Wert |
|---|---|
| Thema-Ordner | `01_EM_Kopplung_und_Verluste` |
| Datengrundlage | `Tabellen/em_frequenzreihe_edelstahl_unterring_150W.txt` und `Tabellen/em_frequenzreihe_aluminium_unterring_150W.txt` |
| Modell / Rechnung | COMSOL, elektromagnetische Loesung, Geometrie v11. Acht direkte Laeufe an den physikalisch zusammengehoerigen (f, sigma_p)-Paaren, keine Interpolation zwischen den Punkten. |
| Erzeugt mit | `RFN_plot_results.py` (liegt in `Documents/Python utilities/RFN_plot_results/`, ausserhalb des Repos), Funktion `abb01_kopplungsgrad()` |
| Frueherer Dateiname | `abb01_kopplungsgrad` |
| Stand der Daten | 07.11.2026 |

## Was zu sehen ist

`eta_k` ist der Anteil der eingespeisten Spulenleistung, der tatsaechlich
im Plasma landet; der Rest faellt ohmsch in den Metallteilen an. Zwei Kurven:
der Ist-Zustand mit Edelstahl-Unterring und das neue Design mit
Aluminium-Unterring. Die gepunktete senkrechte Linie markiert das Maximum der
Aluminium-Kurve. Aluminium gewinnt ueber den ganzen Bereich, am unteren Ende
rund 4,3 Prozentpunkte, am oberen rund 2,0.

## Achsen und Kurven

- x: Frequenz `f` in MHz, logarithmisch, Ticks bei 2, 3, 4, 6, 10, 13,6,
  27,1 und 40,7 MHz
- y: Kopplungsgrad `eta_k` in Prozent
- blau, Kreise: Ist-Zustand, Edelstahl-Unterring
- rot, Quadrate: neues Design, Aluminium-Unterring

## Festgehaltene Groessen

| Groesse | Wert |
|---|---|
| Gas und Druck | Luft (79 % N2 / 21 % O2) bei 0,02 mbar. Die Plasmaleitfaehigkeit `sigma_p` ist kein freier Parameter, sondern gehoert zur jeweiligen Frequenz: zu jedem `f` der Reihe steht in der Datentabelle das zugehoerige `sigma_p`. |
| Spulenleistung | `P_in` = 150 W — steht nicht in der Bildfusszeile, weil `eta_k` aus der linearen Feldloesung folgt und damit leistungsunabhaengig ist |
| Geometrie | v11 (neue Blendenaufnahme), siehe `00_Modelle_und_Geometrie/geometrie_v11_parameterliste.txt` |

## Wie es entstanden ist

Je Frequenz ein eigener COMSOL-Lauf mit der zu dieser Frequenz passenden
Plasmaleitfaehigkeit. `eta_k` wird aus der Leistungsaufteilung der Feldloesung
abgelesen, nicht nachtraeglich modelliert. Fuer 4 MHz ist der Referenzwert
`P_met_ref` am 06.11. im Modell nachgemessen worden und mit 1,968 W gegen den
Tabellenwert 1,9732 W bestaetigt, also 0,3 Prozent Abweichung.

## Einschraenkungen

> **Wichtig: die Ist-Zustand-Werte sind unbestaetigt.** `eta_k` und
> `P_met_ref` der Edelstahl-Reihe stammen aus einem frueheren Modellzustand
> und sind in der jetzigen Modelldatei nie nachgerechnet worden. Laut
> `rfn-sweep41-befund.md` war das Modell elektrisch durchgaengig in der
> Aluminium-Konfiguration. Die Zahlen sind nicht widerlegt, aber auch nicht
> belegt. Siehe Befund A4.

Die Bildfusszeile nennt nur Gas und Druck. Das ist Absicht: `eta_k` haengt
nicht von der Leistung ab, eine Angabe `P_in = 150 W` wuerde hier zum
Mitrechnen verleiten, ohne etwas zu erklaeren.

## Belege

Nach der Konvention in [`../BELEGE.md`](../BELEGE.md).

| Angabe | Beleg |
|---|---|
| Zahlenwerte | `Tabellen/em_frequenzreihe_edelstahl_unterring_150W.txt` und `..._aluminium_...txt`, Spalte `eta_k` |
| Achsen, Farben, Kurvenauswahl | `RFN_plot_results.py`, Funktion `abb01_kopplungsgrad()` |
| Einordnung und Randbedingungen | Kopfzeilen der beiden Datendateien (Stand, Lauf, Validierung bei 4 MHz) |
| Eigene Rechnung | keine |
