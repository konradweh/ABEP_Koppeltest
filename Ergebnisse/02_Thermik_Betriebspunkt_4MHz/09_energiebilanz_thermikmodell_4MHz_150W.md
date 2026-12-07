# 09 — Energiebilanz des Thermikmodells bei 4 MHz und 150 W

**Bilddateien.** `Abbildungen_Arbeit/09_energiebilanz_thermikmodell_4MHz_150W.png` und `.pdf` (schmal, kleine Schrift, fuer den Fliesstext der Arbeit) sowie `Abbildungen_Vortrag/09_energiebilanz_thermikmodell_4MHz_150W.png` und `.pdf` (breiter, grosse Schrift, fuer 16:9-Folien). Inhaltlich identisch, nur anders gesetzt.

| Groesse | Wert |
|---|---|
| Thema-Ordner | `02_Thermik_Betriebspunkt_4MHz` |
| Datengrundlage | `Tabellen/energiebilanz_thermikmodell_4MHz_150W.txt` |
| Modell / Rechnung | COMSOL `Spule_test_15_thermik.mph`, Studie 3, Lauf vom 06.11.2026. Volumen- und Flaechenintegrale auf der fertigen Loesung. Geometrie v11, Aluminium-Unterring. |
| Erzeugt mit | `RFN_plot_results.py` (liegt in `Documents/Python utilities/RFN_plot_results/`, ausserhalb des Repos), Funktion `abb07_energiebilanz()` |
| Frueherer Dateiname | `abb07_energiebilanz` |
| Stand der Daten | 07.11.2026 |

## Was zu sehen ist

Zwei gestapelte Balken: welche Leistung ins Modell hineingeht und
wohin sie wieder abfliesst. Das ist die Schliessprobe des Thermikmodells —
wenn beide Balken gleich lang sind, geht keine Energie verloren. Hinein
kommen 47,079 W, davon 29,040 W ueber die Glasinnenwand aus dem Plasma und
14,431 W als Volumenverlust in der Spule. Hinaus geht der groesste Teil, 36,536 W,
ueber die Konvektion am Unterring.

## Achsen und Kurven

- x: Leistung `P` in W
- y: zwei Balken, `hinein` und `hinaus`
- jeder Posten hat ueber beide Balken hinweg dieselbe Farbe
- Posten unter 0,1 W sind weggelassen, sie waeren nicht sichtbar

## Festgehaltene Groessen

| Groesse | Wert |
|---|---|
| Frequenz | `f` = 4 MHz |
| Spulenleistung | `P_in` = 150 W |
| Spulenstrom | steht in der Bildfusszeile, aus der Sweepzeile gelesen |
| Wandanteil | `f_wand` = 0,22 |
| Konfiguration | neues Design, Aluminium-Unterring |
| Geometrie | v11 |

## Wie es entstanden ist

Die Posten werden als Volumen- bzw. Flaechenintegrale auf der fertigen
Loesung ausgewertet. Unabhaengige Schliessprobe des Metallverlusts:
14,431 W (Spule) + 3,571 W (Metallraender) = 18,002 W gegen
`P_ohm` = (1 - 0,88) * 150 W = 18,000 W. Abweichung 0,01 Prozent.

## Einschraenkungen

Die Bilanz gilt fuer genau diesen einen Betriebspunkt.

## Belege

Nach der Konvention in [`../BELEGE.md`](../BELEGE.md).

| Angabe | Beleg |
|---|---|
| Zahlenwerte | `Tabellen/energiebilanz_thermikmodell_4MHz_150W.txt` |
| Achsen, Farben, Kurvenauswahl | `RFN_plot_results.py`, Funktion `abb07_energiebilanz()` |
| Einordnung und Randbedingungen | Kopfzeile derselben Datei (Schliessprobe 18,002 gegen 18,000 W) |
| Eigene Rechnung | keine |
