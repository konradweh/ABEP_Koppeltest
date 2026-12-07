# 06 — Wechselstromwiderstand der Spule und gemessener Skineffekt-Exponent

**Bilddateien.** `Abbildungen_Arbeit/06_spulenwiderstand_ueber_frequenz_skineffekt.png` und `.pdf` (schmal, kleine Schrift, fuer den Fliesstext der Arbeit) sowie `Abbildungen_Vortrag/06_spulenwiderstand_ueber_frequenz_skineffekt.png` und `.pdf` (breiter, grosse Schrift, fuer 16:9-Folien). Inhaltlich identisch, nur anders gesetzt.

| Groesse | Wert |
|---|---|
| Thema-Ordner | `01_EM_Kopplung_und_Verluste` |
| Datengrundlage | `Tabellen/leistungsbilanz_sweep_33_punkte.txt`, Spalte `R_Cu_Ohm`, nur die Zeilen mit `P_in` = 150 W |
| Modell / Rechnung | COMSOL `Spule_test_15_thermik.mph`, Studie 3, Lauf vom 06.11.2026 abends. Geometrie v11, Aluminium-Unterring. |
| Erzeugt mit | `RFN_plot_results.py` (liegt in `Documents/Python utilities/RFN_plot_results/`, ausserhalb des Repos), Funktion `abb09_spulenwiderstand()` |
| Frueherer Dateiname | `abb09_spulenwiderstand` |
| Stand der Daten | 10.11.2026 |

## Was zu sehen ist

Doppeltlogarithmische Auftragung des Kupferwiderstands ueber der
Frequenz mit angepasster Potenzfunktion. Der Exponent wird aus der Steigung
bestimmt und **nicht** mit dem Lehrbuchwert 0,5 angenommen. Er geht in die
geschlossene Form der Optimumsfrequenz ein, deshalb lohnt die Muehe. Das
Skript gibt den gemessenen Wert beim Lauf auf der Konsole aus.

## Achsen und Kurven

- x: Frequenz `f` in MHz, logarithmisch
- y: Kupferwiderstand `R_Cu` in Ohm, logarithmisch
- blaue Kreise: Werte aus der Feldloesung
- graue Linie: Potenzanpassung, Exponent steht in der Legende

## Festgehaltene Groessen

| Groesse | Wert |
|---|---|
| Konfiguration | neues Design, Aluminium-Unterring |
| Ausgewertet bei | `P_in` = 150 W |
| Stromabhaengigkeit | keine — `R_Cu` folgt aus der linearen Feldloesung |
| Geometrie | v11 |

## Wie es entstanden ist

Lineare Regression von log(`R_Cu`) gegen log(`f`) ueber die acht
150-W-Zeilen des Sweeps. Zum Vergleich: die Richardson-Extrapolation ueber
zwei Netzstufen liefert einen Proximity-Faktor von 2,28 mit einer
Unsicherheit von 0,05 (siehe `Tabellen/modellkennwerte_und_validierung.txt`).

## Einschraenkungen

Acht Punkte ueber eine knappe Dekade. Der Exponent ist damit belastbar,
aber keine Praezisionsmessung.

## Belege

Nach der Konvention in [`../BELEGE.md`](../BELEGE.md).

| Angabe | Beleg |
|---|---|
| Zahlenwerte | `Tabellen/leistungsbilanz_sweep_33_punkte.txt`, Spalte `R_Cu_Ohm`, Zeilen mit `P_in` = 150 W |
| Achsen, Farben, Kurvenauswahl | `RFN_plot_results.py`, Funktion `abb09_spulenwiderstand()` |
| Einordnung und Randbedingungen | `Projektdokumente/rfn-sweep41-befund.md` (acht `R_Cu`-Werte, Anpassung f^0,465); `Tabellen/modellkennwerte_und_validierung.txt` (Proximity-Faktor 2,28) |
| Eigene Rechnung | Abgleich der acht `R_Cu`-Werte des Dokuments gegen die Tabelle, Abweichung unter 4e-5 Ohm |
