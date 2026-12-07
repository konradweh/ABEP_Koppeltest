# 11 — Bauteiltemperaturen ueber der Frequenz bei 150 W

**Bilddateien.** `Abbildungen_Arbeit/11_bauteiltemperaturen_ueber_frequenz_150W.png` und `.pdf` (schmal, kleine Schrift, fuer den Fliesstext der Arbeit) sowie `Abbildungen_Vortrag/11_bauteiltemperaturen_ueber_frequenz_150W.png` und `.pdf` (breiter, grosse Schrift, fuer 16:9-Folien). Inhaltlich identisch, nur anders gesetzt.

| Groesse | Wert |
|---|---|
| Thema-Ordner | `03_Thermik_Sweep_und_Betriebskarten` |
| Datengrundlage | `Tabellen/bauteiltemperaturen_sweep_33_punkte.txt`, Zeilen mit `P_in` = 150 W |
| Modell / Rechnung | COMSOL `Spule_test_15_thermik.mph`, Studie 3, Lauf vom 06.11.2026 abends. Geometrie v11, Aluminium-Unterring. |
| Erzeugt mit | `RFN_plot_results.py` (liegt in `Documents/Python utilities/RFN_plot_results/`, ausserhalb des Repos), Funktion `abb10_temperatur_ueber_frequenz()` |
| Frueherer Dateiname | `abb10_temperatur_ueber_frequenz` |
| Stand der Daten | 10.11.2026 |

## Was zu sehen ist

Hauptbild der Thermik. Die vier interessanten Bauteile einzeln, die
uebrigen fuenf als graues Band, weil sie dicht beieinander und weit unten
liegen. Die Spulentemperatur hat ein Minimum; die gepunktete Linie markiert
es. Das Minimum liegt nicht bei derselben Frequenz wie das Verlustminimum
aus Abbildung 02, weil die Waerme je nach Frequenz anders im Bauteil
verteilt ist.

## Achsen und Kurven

- x: Frequenz `f` in MHz, logarithmisch
- y: Maximaltemperatur `T_max` in Grad Celsius
- blau/Kreise: Spule; rot/Quadrate: Glas; gruen/Dreieck auf: Ring oben;
  violett/Dreieck ab: Dichtring
- graues Band: Spanne ueber Blende, Klemmring, Abdeckblech, Edelstahlring
  und Traeger, also die Teile mit Kontakt zur Frontplatte
- gepunktete blaue Linie: Frequenz des Spulentemperatur-Minimums

## Festgehaltene Groessen

| Groesse | Wert |
|---|---|
| Spulenleistung | `P_in` = 150 W |
| Konfiguration | neues Design, Aluminium-Unterring |
| Geometrie | v11 |

| Waermeuebergang Unterring an Frontplatte | `h_anb` = 2000 W/(m^2 K) |
| Kontaktleitwert Bauteilfugen | `h_kont` = 500 W/(m^2 K) |
| Waermeleitfaehigkeit GFK-Traeger | `k_tr` = 160 W/(m K) |
| Waermeleitfaehigkeit Edelstahlring | `k_st` = 160 W/(m K) |
| Anteil der Plasmaleistung, der die Glaswand heizt | `f_wand` = 0,22 |

## Wie es entstanden ist

Acht Frequenzpunkte aus dem Sweep bei je 150 W. Die Temperaturen stehen
in der Tabelle bereits in Grad Celsius.

## Einschraenkungen

Die drei Waermepfade `h_anb`, `h_kont` und `k_tr`/`k_st` sind der groesste
Unsicherheitsposten des Thermikmodells. Sie entscheiden ueber das absolute
Temperaturniveau; die Form der Kurven ueber der Frequenz haengt deutlich
weniger an ihnen. Absolutwerte deshalb nicht als Vorhersage lesen, sondern
als Niveau unter den angegebenen Annahmen.

## Belege

Nach der Konvention in [`../BELEGE.md`](../BELEGE.md).

| Angabe | Beleg |
|---|---|
| Zahlenwerte | `Tabellen/bauteiltemperaturen_sweep_33_punkte.txt`, Zeilen mit `P_in` = 150 W |
| Achsen, Farben, Kurvenauswahl | `RFN_plot_results.py`, Funktion `abb10_temperatur_ueber_frequenz()` |
| Einordnung und Randbedingungen | `Projektdokumente/rfn-thermik-frequenzreihe-ergebnis.md` (Minimum 13,56 MHz bei 267 Grad C, Glas ueber eine Dekade nahezu unempfindlich) |
| Eigene Rechnung | Nachrechnung des Minimums aus der Tabelle: 267,2 Grad C bei 13,56 MHz |
