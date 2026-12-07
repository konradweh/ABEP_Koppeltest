# 14 — Spulentemperatur ueber der Frequenz bei geregelter Plasmaleistung

**Bilddateien.** `Abbildungen_Arbeit/14_spulentemperatur_bei_geregelter_plasmaleistung.png` und `.pdf` (schmal, kleine Schrift, fuer den Fliesstext der Arbeit) sowie `Abbildungen_Vortrag/14_spulentemperatur_bei_geregelter_plasmaleistung.png` und `.pdf` (breiter, grosse Schrift, fuer 16:9-Folien). Inhaltlich identisch, nur anders gesetzt.

| Groesse | Wert |
|---|---|
| Thema-Ordner | `03_Thermik_Sweep_und_Betriebskarten` |
| Datengrundlage | `Tabellen/betrieb_bei_geregelter_plasmaleistung.txt` |
| Modell / Rechnung | Abgeleitet aus demselben Sweep, **ohne** neue Rechnung. Geometrie v11, Aluminium-Unterring. |
| Erzeugt mit | `RFN_plot_results.py` (liegt in `Documents/Python utilities/RFN_plot_results/`, ausserhalb des Repos), Funktion `abb15_regelung_plasmaleistung()` |
| Frueherer Dateiname | `abb15_regelung_plasmaleistung` |
| Stand der Daten | 10.11.2026 |

## Was zu sehen ist

Gegenprobe. In allen Bildern davor wird die **Spulen**leistung
festgehalten. Haelt man stattdessen die **Plasma**leistung fest — das ist der
Betriebsfall, der den Nutzer interessiert — bleibt das Optimum, wo es ist.
Das Ergebnis ist also keine Folge der gewaehlten Normierung.

## Achsen und Kurven

- x: Frequenz `f` in MHz, logarithmisch
- y: Maximaltemperatur der Spule `T_max,Spule` in Grad Celsius
- je eine Kurve pro Plasmaleistungsstufe

## Festgehaltene Groessen

| Groesse | Wert |
|---|---|
| Konfiguration | neues Design, Aluminium-Unterring |
| Geometrie | v11 |
| Zusammenhang | `P_plasma` = `eta_k` * `P_in`, also entspricht eine feste Plasmaleistung genau dem Punkt `P_in` = `P_plasma` / `eta_k` auf derselben Leistungsleiter |

| Waermeuebergang Unterring an Frontplatte | `h_anb` = 2000 W/(m^2 K) |
| Kontaktleitwert Bauteilfugen | `h_kont` = 500 W/(m^2 K) |
| Waermeleitfaehigkeit GFK-Traeger | `k_tr` = 160 W/(m K) |
| Waermeleitfaehigkeit Edelstahlring | `k_st` = 160 W/(m K) |
| Anteil der Plasmaleistung, der die Glaswand heizt | `f_wand` = 0,22 |

## Wie es entstanden ist

Keine neue Simulation. Begruendung: bei fester Frequenz skaliert das
ganze Modell mit I^2. `R_plasma` = 2 * `P_plasma` / I^2 und
`R_metall` = 2 * `P_metall` / I^2 sind stromunabhaengig und wurden aus den
150-W-Zeilen bestimmt. Daraus `I_Spule` = sqrt(2 * `P_plasma` / `R_plasma`)
als Amplitude; die Spulentemperatur folgt durch **lineare Interpolation**
entlang der gerechneten Leistungsleiter.

## Einschraenkungen

Die drei Waermepfade `h_anb`, `h_kont` und `k_tr`/`k_st` sind der groesste
Unsicherheitsposten des Thermikmodells. Sie entscheiden ueber das absolute
Temperaturniveau; die Form der Kurven ueber der Frequenz haengt deutlich
weniger an ihnen. Absolutwerte deshalb nicht als Vorhersage lesen, sondern
als Niveau unter den angegebenen Annahmen.

Die Temperaturen sind interpoliert, nicht gerechnet. Zwischen den
Stuetzstellen 40, 60, 90, 120 und 150 W wird linear genaehert, obwohl der
Zusammenhang leicht gekruemmt ist.

## Belege

Nach der Konvention in [`../BELEGE.md`](../BELEGE.md).

| Angabe | Beleg |
|---|---|
| Zahlenwerte | `Tabellen/betrieb_bei_geregelter_plasmaleistung.txt` |
| Achsen, Farben, Kurvenauswahl | `RFN_plot_results.py`, Funktion `abb15_regelung_plasmaleistung()` |
| Einordnung und Randbedingungen | Kopfzeile derselben Datei (Herleitung ohne neue Rechnung, lineare Interpolation) |
| Eigene Rechnung | keine |
