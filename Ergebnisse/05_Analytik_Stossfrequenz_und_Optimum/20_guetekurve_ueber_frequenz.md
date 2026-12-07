# 20 — Guetekurve: Verhaeltnis von induktivem zu Spulenwiderstand ueber der Frequenz

**Bilddateien.** `Abbildungen_Vortrag/20_guetekurve_ueber_frequenz.png` und `.pdf`. Es gibt nur die Vortragsvariante; das erzeugende Skript kennt keinen zweiten Stil.

| Groesse | Wert |
|---|---|
| Thema-Ordner | `05_Analytik_Stossfrequenz_und_Optimum` |
| Datengrundlage | `Tabellen/lxcat_querschnitte_n2_o2_rohexport.txt` |
| Modell / Rechnung | Eigene Python-Rechnung, **kein COMSOL**. Querschnitte aus der LXCat-Datenbank, Mittelung ueber eine Maxwell-Verteilung. |
| Erzeugt mit | `nu_m_plots.py` (liegt in `Documents/Python utilities/LXCat/`, ausserhalb des Repos), Funktion `fig_quality_curve()`. Hilfsmodule `lxcat_parse.py` und `nu_m_maxwell.py` im selben Ordner. |
| Frueherer Dateiname | `abb_B_optimum_kurve` |
| Stand der Daten | 18.11.2026 (Bilddatei), Daten abgerufen 07.11.2026 |

## Was zu sehen ist

Das Optimum aus der analytischen Seite, unabhaengig von COMSOL.
Aufgetragen ist `R_ind` / `R_Spule`, auf das jeweilige Maximum normiert. Fuer
Luft liegt das Optimum bei 14,5 bis 19 MHz, je nach Querschnittsdatensatz,
und es ist **flach** — das ist die eigentliche Aussage. Zum Vergleich ist die
frueher verwendete Annahme eines konstanten `nu` = 5,7e7 1/s als graue
gepunktete Kurve eingezeichnet. Die drei ISM-Frequenzen sind als senkrechte
Linien markiert.

## Achsen und Kurven

- x: Frequenz in MHz, logarithmisch, Ticks bei 2, 3, 5, 10, 20, 40
- y: `R_ind` / `R_Spule`, auf das Maximum normiert
- grau gepunktet: bisherige Annahme, konstantes `nu` = 5,7e7 1/s
- farbige Kurven: Luft nach Biagi (elastisch) und nach Phelps/IST-Lisbon
  (effektiv)
- Kreis auf jeder Kurve: ihr Maximum
- gestrichelte senkrechte Linien: 13,56 / 27,12 / 40,68 MHz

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

Die Mischung 79 % N2 / 21 % O2 wird ueber die Maxwell-gemittelte
Stossfrequenz gebildet, danach `omega^1,5 * g(omega)` ausgewertet und auf das
Maximum normiert. Das `omega^1,5` steckt den Skineffekt mit `alpha` = 0,5
hinein.

## Einschraenkungen

Nur Vortragsstil, siehe Abbildung 19.

Die Normierung auf das jeweilige Maximum verdeckt, dass die Kurven
unterschiedlich hoch liegen. Das Bild beantwortet die Frage "wo liegt das
Optimum", nicht "wie gut ist es".

## Belege

Nach der Konvention in [`../BELEGE.md`](../BELEGE.md).

| Angabe | Beleg |
|---|---|
| Zahlenwerte | derselbe LXCat-Export |
| Achsen, Farben, Kurvenauswahl | `nu_m_plots.py`, Funktion `fig_quality_curve()` |
| Einordnung und Randbedingungen | `nu_m_maxwell.py`, Konstanten `TE_EV`, `P_PA`, `TGAS`, `N_G` |
| Eigene Rechnung | keine |
