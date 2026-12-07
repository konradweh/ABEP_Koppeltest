# 05 — Aufteilung des Metallverlusts auf die Bauteile bei 4 MHz

**Bilddateien.** `Abbildungen_Arbeit/05_metallverlust_nach_bauteil_4MHz.png` und `.pdf` (schmal, kleine Schrift, fuer den Fliesstext der Arbeit) sowie `Abbildungen_Vortrag/05_metallverlust_nach_bauteil_4MHz.png` und `.pdf` (breiter, grosse Schrift, fuer 16:9-Folien). Inhaltlich identisch, nur anders gesetzt.

| Groesse | Wert |
|---|---|
| Thema-Ordner | `01_EM_Kopplung_und_Verluste` |
| Datengrundlage | `Tabellen/metallverlust_nach_bauteil_4MHz.txt` |
| Modell / Rechnung | COMSOL, elektromagnetische Loesung, Geometrie v11, Ist-Zustand. Getrennte Impedanz-Randbedingung je Metallteil, damit der Verlust einzeln integriert werden kann. |
| Erzeugt mit | `RFN_plot_results.py` (liegt in `Documents/Python utilities/RFN_plot_results/`, ausserhalb des Repos), Funktion `abb05_verlustaufteilung()` |
| Frueherer Dateiname | `abb05_verlustaufteilung` |
| Stand der Daten | 07.11.2026 |

## Was zu sehen ist

Balkendiagramm: welches Metallteil wieviel Prozent des gesamten
Metallverlusts traegt. Die Kupferspule selbst macht 62,3 Prozent aus, der
Edelstahlring 29,8 Prozent — knapp ein Drittel der Verluste sitzt in einem
Teil, das nichts zur Kopplung beitraegt.

Dass daraus die Umstellung auf Aluminium folgte, ist belegt: die
Gesamtzusammenfassung fuehrt den Werkstoffwechsel unter *Entwicklung der
unteren Aufnahme* und beziffert den Gewinn mit 15 bis 32 Prozent weniger
Metallverlust und 2 bis 3,5 Prozentpunkten mehr Kopplungsgrad. Bei 40,68 MHz steigt der Anteil des
Edelstahlrings auf rund 45 Prozent.

## Achsen und Kurven

- x: Anteil am Gesamtverlust in Prozent, 0 bis 104
- y: Bauteile, nach Anteil sortiert — Kupfer (Spule), Edelstahlring,
  Klemmring und Abdeckblech, Blende und Rest
- Zahlenwert steht rechts neben jedem Balken

## Festgehaltene Groessen

| Groesse | Wert |
|---|---|
| Frequenz | `f` = 4 MHz |
| Konfiguration | Ist-Zustand, Edelstahl-Unterring |
| Auswertung bei | `I_ref` = 5 A Amplitude |
| Summe | `P_met_ref` = 2,5327 W |
| Stromabhaengigkeit | keine — die **Anteile** sind stromunabhaengig, weil alle Verluste mit I^2 skalieren |
| Geometrie | v11 |

## Wie es entstanden ist

Jedes Metallteil bekommt im Modell eine eigene Impedanz-Randbedingung.
Der Oberflaechenverlust wird je Randbedingung integriert und auf die Summe
bezogen. Die Summe stimmt mit dem `P_met_ref` der Ist-Reihe bei 4 MHz
ueberein.

## Einschraenkungen

> **Wichtig: die Ist-Zustand-Werte sind unbestaetigt.** `eta_k` und
> `P_met_ref` der Edelstahl-Reihe stammen aus einem frueheren Modellzustand
> und sind in der jetzigen Modelldatei nie nachgerechnet worden. Laut
> `rfn-sweep41-befund.md` war das Modell elektrisch durchgaengig in der
> Aluminium-Konfiguration. Die Zahlen sind nicht widerlegt, aber auch nicht
> belegt. Siehe Befund A4.

Gilt fuer 4 MHz. Die Aufteilung verschiebt sich mit der Frequenz deutlich
zugunsten des Edelstahlrings. Absolutwerte in W gelten nur bei `I_ref` = 5 A;
die Prozentanteile gelten bei jedem Strom.

## Belege

Nach der Konvention in [`../BELEGE.md`](../BELEGE.md).

| Angabe | Beleg |
|---|---|
| Zahlenwerte | `Tabellen/metallverlust_nach_bauteil_4MHz.txt` |
| Achsen, Farben, Kurvenauswahl | `RFN_plot_results.py`, Funktion `abb05_verlustaufteilung()` |
| Einordnung und Randbedingungen | Kopfzeile derselben Datei (45 Prozent bei 40,68 MHz, Summe gegen `P_met_ref`); `ABEP_Gesamtzusammenfassung.md`, Abschnitt *Frequenzreihe mit Plasma* (Alu senkt den Metallverlust um 15 bis 32 Prozent) |
| Eigene Rechnung | keine |
