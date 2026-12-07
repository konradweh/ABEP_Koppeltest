# 12 — Spulentemperatur ueber dem Spulenstrom, je Frequenz eine Kurve

**Bilddateien.** `Abbildungen_Arbeit/12_spulentemperatur_ueber_spulenstrom.png` und `.pdf` (schmal, kleine Schrift, fuer den Fliesstext der Arbeit) sowie `Abbildungen_Vortrag/12_spulentemperatur_ueber_spulenstrom.png` und `.pdf` (breiter, grosse Schrift, fuer 16:9-Folien). Inhaltlich identisch, nur anders gesetzt.

| Groesse | Wert |
|---|---|
| Thema-Ordner | `03_Thermik_Sweep_und_Betriebskarten` |
| Datengrundlage | `Tabellen/bauteiltemperaturen_sweep_33_punkte.txt` |
| Modell / Rechnung | COMSOL `Spule_test_15_thermik.mph`, Studie 3, Lauf vom 06.11.2026 abends. Geometrie v11, Aluminium-Unterring. |
| Erzeugt mit | `RFN_plot_results.py` (liegt in `Documents/Python utilities/RFN_plot_results/`, ausserhalb des Repos), Funktion `abb11_temperatur_ueber_strom()` |
| Frueherer Dateiname | `abb11_temperatur_ueber_strom` |
| Stand der Daten | 10.11.2026 |

## Was zu sehen ist

Die Maximaltemperatur der Spule, aufgetragen ueber dem Strom statt ueber
der Leistung. Der Strom ist die physikalisch treibende Groesse — die
Verlustleistung in der Spule geht mit seinem Quadrat. Nur die Frequenzen mit
vollstaendiger Leistungsleiter (mindestens drei Punkte) sind gezeichnet.

## Achsen und Kurven

- x: Spulenstrom, **Amplitude** `I_Spule` in A
- y: Maximaltemperatur der Spule `T_max,Spule` in Grad Celsius
- fuenf Kurven, je eine Frequenz

## Festgehaltene Groessen

| Groesse | Wert |
|---|---|
| Leistungsstufen je Kurve | 40, 60, 90, 120, 150 W |
| Konfiguration | neues Design, Aluminium-Unterring |
| Geometrie | v11 |
| Leistung | laeuft mit und steht deshalb bewusst **nicht** als fester Wert in der Fusszeile |

| Waermeuebergang Unterring an Frontplatte | `h_anb` = 2000 W/(m^2 K) |
| Kontaktleitwert Bauteilfugen | `h_kont` = 500 W/(m^2 K) |
| Waermeleitfaehigkeit GFK-Traeger | `k_tr` = 160 W/(m K) |
| Waermeleitfaehigkeit Edelstahlring | `k_st` = 160 W/(m K) |
| Anteil der Plasmaleistung, der die Glaswand heizt | `f_wand` = 0,22 |

## Wie es entstanden ist

Dieselben Sweepzeilen wie Abbildung 11, nur anders aufgetragen.

## Einschraenkungen

Die drei Waermepfade `h_anb`, `h_kont` und `k_tr`/`k_st` sind der groesste
Unsicherheitsposten des Thermikmodells. Sie entscheiden ueber das absolute
Temperaturniveau; die Form der Kurven ueber der Frequenz haengt deutlich
weniger an ihnen. Absolutwerte deshalb nicht als Vorhersage lesen, sondern
als Niveau unter den angegebenen Annahmen.

x-Achse ist die **Amplitude**, Abbildung 10 tragt den Effektivwert auf.

## Belege

Nach der Konvention in [`../BELEGE.md`](../BELEGE.md).

| Angabe | Beleg |
|---|---|
| Zahlenwerte | `Tabellen/bauteiltemperaturen_sweep_33_punkte.txt` |
| Achsen, Farben, Kurvenauswahl | `RFN_plot_results.py`, Funktion `abb11_temperatur_ueber_strom()` |
| Einordnung und Randbedingungen | keine ueber den Quelltext hinaus |
| Eigene Rechnung | keine |
