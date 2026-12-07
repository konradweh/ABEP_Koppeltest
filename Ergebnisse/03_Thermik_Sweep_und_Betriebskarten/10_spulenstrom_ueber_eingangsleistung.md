# 10 — Spulenstrom ueber der Eingangsleistung, fuenf Frequenzen

**Bilddateien.** `Abbildungen_Arbeit/10_spulenstrom_ueber_eingangsleistung.png` und `.pdf` (schmal, kleine Schrift, fuer den Fliesstext der Arbeit) sowie `Abbildungen_Vortrag/10_spulenstrom_ueber_eingangsleistung.png` und `.pdf` (breiter, grosse Schrift, fuer 16:9-Folien). Inhaltlich identisch, nur anders gesetzt.

| Groesse | Wert |
|---|---|
| Thema-Ordner | `03_Thermik_Sweep_und_Betriebskarten` |
| Datengrundlage | `Tabellen/leistungsleiter_spulenstrom.txt` |
| Modell / Rechnung | Analytisch aus der Leistungskette, **keine** eigene Feldrechnung. Die Eingangsgroessen `eta_k` und `P_met_ref` stammen aus der EM-Frequenzreihe mit Aluminium-Unterring. Geometrie v11. |
| Erzeugt mit | `RFN_plot_results.py` (liegt in `Documents/Python utilities/RFN_plot_results/`, ausserhalb des Repos), Funktion `abb08_leistungsleiter()` |
| Frueherer Dateiname | `abb08_leistungsleiter` |
| Stand der Daten | 07.11.2026 |

## Was zu sehen ist

Die sogenannte Leistungsleiter: zu jeder der fuenf Frequenzen der Strom,
den die Spule bei 40, 60, 90, 120 und 150 W fuehren muss. Diese 25
Kombinationen sind zugleich der zweite Block des 41-Punkt-Sweeps; die
Temperaturen dazu liefert Abbildung 12.

## Achsen und Kurven

- x: Eingangsleistung `P_in` in W, linear
- y: Spulenstrom `I_Spule` in A, **Effektivwert**
- fuenf Kurven, je eine Frequenz, Okabe-Ito-Farbreihenfolge

## Festgehaltene Groessen

| Groesse | Wert |
|---|---|
| Frequenzen | 3, 4, 13,56, 27,12 und 40,68 MHz |
| Leistungsstufen | 40, 60, 90, 120, 150 W |
| Referenzstrom | `I_ref` = 5 A Amplitude |
| Rechenvorschrift | `I_Spule` = `I_ref` * sqrt((1 - `eta_k`) * `P_in` / `P_met_ref`) |
| Konfiguration | neues Design, Aluminium-Unterring |
| Geometrie | v11 |

## Wie es entstanden ist

Rein analytisch. Bei fester Frequenz skaliert das ganze lineare Modell
mit I^2, deshalb braucht es fuer die Zwischenleistungen keine neuen Laeufe —
der Strom folgt aus der Wurzel des Leistungsverhaeltnisses. `eta_k` und
`P_met_ref` je Frequenz kommen aus der gerechneten EM-Reihe.

## Einschraenkungen

Aufgetragen ist der **Effektivwert**. Die Betriebskarten 13 und 15 tragen
dagegen die Amplitude auf.

## Belege

Nach der Konvention in [`../BELEGE.md`](../BELEGE.md).

| Angabe | Beleg |
|---|---|
| Zahlenwerte | `Tabellen/leistungsleiter_spulenstrom.txt` |
| Achsen, Farben, Kurvenauswahl | `RFN_plot_results.py`, Funktion `abb08_leistungsleiter()` |
| Einordnung und Randbedingungen | Kopfzeile derselben Datei (analytisch, nicht gerechnet) |
| Eigene Rechnung | keine |
