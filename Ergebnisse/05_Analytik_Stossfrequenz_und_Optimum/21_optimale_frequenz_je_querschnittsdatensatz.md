# 21 — Optimale Frequenz je LXCat-Querschnittsdatensatz

**Bilddateien.** `Abbildungen_Vortrag/21_optimale_frequenz_je_querschnittsdatensatz.png` und `.pdf`. Es gibt nur die Vortragsvariante; das erzeugende Skript kennt keinen zweiten Stil.

| Groesse | Wert |
|---|---|
| Thema-Ordner | `05_Analytik_Stossfrequenz_und_Optimum` |
| Datengrundlage | `Tabellen/lxcat_querschnitte_n2_o2_rohexport.txt` |
| Modell / Rechnung | Eigene Python-Rechnung, **kein COMSOL**. Querschnitte aus der LXCat-Datenbank, Mittelung ueber eine Maxwell-Verteilung. |
| Erzeugt mit | `nu_m_plots.py` (liegt in `Documents/Python utilities/LXCat/`, ausserhalb des Repos), Funktion `fig_fopt_dots()`. Hilfsmodule `lxcat_parse.py` und `nu_m_maxwell.py` im selben Ordner. |
| Frueherer Dateiname | `abb_C_fopt_datensaetze` |
| Stand der Daten | 18.11.2026 (Bilddatei), Daten abgerufen 07.11.2026 |

## Was zu sehen ist

Die Streuung aus Abbildung 20, auf einen Blick. Je Datensatz ein Punkt
auf der `f_opt`-Achse. Fuer Luft ergibt sich der Bereich 14,5 bis 19 MHz. Das
ist die ehrliche Antwort auf die Frage nach der optimalen Frequenz: kein
Einzelwert, sondern eine Spanne, die aus der Unsicherheit der
Querschnittsdaten folgt.

## Achsen und Kurven

- x: optimale Frequenz `f_opt` in MHz
- y: die einzelnen LXCat-Datensaetze
- Punkte, je Datensatz einer

## Festgehaltene Groessen

| Groesse | Wert |
|---|---|
| Gas | Luft, 79 % N2 / 21 % O2 |
| Druck | `p` = 0,02 mbar (= 2,0 Pa) |
| Gastemperatur | `T_gas` = 430 K |
| Elektronentemperatur | `T_e` = 4,5 eV, Maxwell-Verteilung |
| Teilchendichte | `n_g` = `p` / (`k_B` * `T_gas`), folgt aus den beiden Werten darueber und steht deshalb nicht im Bild |
| Datenquelle | LXCat, www.lxcat.net, abgerufen 07.11.2026 |

## Wie es entstanden ist

Zu jedem Datensatz wird die Guetekurve einzeln ausgewertet und ihr
Maximum abgelesen.

## Einschraenkungen

Nur Vortragsstil, siehe Abbildung 19.

Gilt fuer 0,02 mbar und 430 K. Bei anderem Druck verschiebt sich die ganze
Spanne proportional mit — siehe Abbildung 17.

## Belege

Nach der Konvention in [`../BELEGE.md`](../BELEGE.md).

| Angabe | Beleg |
|---|---|
| Zahlenwerte | derselbe LXCat-Export |
| Achsen, Farben, Kurvenauswahl | `nu_m_plots.py`, Funktion `fig_fopt_dots()` |
| Einordnung und Randbedingungen | `ABEP_Gesamtzusammenfassung.md`, Abschnitt *Druck und Stossquerschnitt* (Spanne 14,5 bis 19 MHz) |
| Eigene Rechnung | keine |
