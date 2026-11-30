# 08 — Maximaltemperaturen aller Bauteile bei 4 MHz und 150 W

**Bilddateien.** `Abbildungen_Arbeit/08_bauteiltemperaturen_4MHz_150W.png` und `.pdf` (schmal, kleine Schrift, fuer den Fliesstext der Arbeit) sowie `Abbildungen_Vortrag/08_bauteiltemperaturen_4MHz_150W.png` und `.pdf` (breiter, grosse Schrift, fuer 16:9-Folien). Inhaltlich identisch, nur anders gesetzt.

| Groesse | Wert |
|---|---|
| Thema-Ordner | `02_Thermik_Betriebspunkt_4MHz` |
| Datengrundlage | `03_Thermik_Sweep_und_Betriebskarten/Tabellen/bauteiltemperaturen_sweep_33_punkte.txt`, die Zeile mit `f` = 4 MHz und `P_in` = 150 W |
| Modell / Rechnung | COMSOL `Spule_test_15_thermik.mph`, Studie 3, Lauf vom 06.11.2026 abends. Geometrie v11, Aluminium-Unterring. |
| Erzeugt mit | `RFN_plot_results.py` (liegt in `Documents/Python utilities/RFN_plot_results/`, ausserhalb des Repos), Funktion `abb06_temperaturen()` |
| Frueherer Dateiname | `abb06_temperaturen` |
| Stand der Daten | 10.11.2026 |

## Was zu sehen ist

Balkendiagramm der Maximaltemperaturen, nach Hoehe sortiert. Die Spule
ist rot hervorgehoben, sie ist das heisseste Teil. Die gestrichelte Linie bei
183 Grad Celsius markiert den Schmelzpunkt von Weichlot Sn60Pb40.

## Achsen und Kurven

- x: Maximaltemperatur `T_max` in Grad Celsius
- y: Bauteile, absteigend sortiert — Spule, Glas, Ring oben, Dichtring,
  Blende, Klemmring, Edelstahlring, Abdeckblech, Traeger
- rot: Spule; blau: alle uebrigen
- gestrichelte graue Linie: 183 Grad Celsius

## Festgehaltene Groessen

| Groesse | Wert |
|---|---|
| Frequenz | `f` = 4 MHz |
| Spulenleistung | `P_in` = 150 W |
| Spulenstrom | steht in der Bildfusszeile, als Amplitude **und** Effektivwert; das Skript liest ihn aus derselben Sweepzeile wie die Temperaturen, damit er nie veraltet |
| Konfiguration | neues Design, Aluminium-Unterring |
| Geometrie | v11 |

| Waermeuebergang Unterring an Frontplatte | `h_anb` = 2000 W/(m^2 K) |
| Kontaktleitwert Bauteilfugen | `h_kont` = 500 W/(m^2 K) |
| Waermeleitfaehigkeit GFK-Traeger | `k_tr` = 160 W/(m K) |
| Waermeleitfaehigkeit Edelstahlring | `k_st` = 160 W/(m K) |
| Anteil der Plasmaleistung, der die Glaswand heizt | `f_wand` = 0,22 |

## Wie es entstanden ist

Wichtig zur Herkunft: dieses Bild kam frueher aus einem eigenen
Einzellauf (`Tabellen/bauteiltemperaturen_4MHz_150W_einzellauf.txt`, Studie 3
vom 06.11., 13:43 Uhr, der erste verifizierte Lauf nach der Loeserreparatur).
Der weicht um ein bis vier Kelvin vom spaeteren Sweep ab. Damit Bild und
Folientabelle aus derselben Quelle stammen, wird jetzt die **Sweepzeile**
verwendet. Die Einzellauf-Tabelle liegt weiterhin daneben, als Beleg und zum
Vergleich.

## Einschraenkungen

Die drei Waermepfade `h_anb`, `h_kont` und `k_tr`/`k_st` sind der groesste
Unsicherheitsposten des Thermikmodells. Sie entscheiden ueber das absolute
Temperaturniveau; die Form der Kurven ueber der Frequenz haengt deutlich
weniger an ihnen. Absolutwerte deshalb nicht als Vorhersage lesen, sondern
als Niveau unter den angegebenen Annahmen.

Die 183-Grad-Linie ist historisch. Die Spulenenden werden inzwischen
hartgeloetet, das Weichlot-Kriterium gilt nicht mehr. Aus demselben Grund ist
die frueher vorhandene Abbildung `abb12` (Grenzleistung am Weichlot)
ersatzlos entfallen; die zugehoerige Tabelle
`03_.../Tabellen/grenzleistung_weichlot_183C.txt` ist nur noch Archiv.
