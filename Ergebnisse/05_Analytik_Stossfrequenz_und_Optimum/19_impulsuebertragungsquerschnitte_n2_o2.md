# 19 — Impulsuebertragungsquerschnitte von Stickstoff und Sauerstoff

**Bilddateien.** `Abbildungen_Vortrag/19_impulsuebertragungsquerschnitte_n2_o2.png` und `.pdf`. Es gibt nur die Vortragsvariante; das erzeugende Skript kennt keinen zweiten Stil.

| Groesse | Wert |
|---|---|
| Thema-Ordner | `05_Analytik_Stossfrequenz_und_Optimum` |
| Datengrundlage | `Tabellen/lxcat_querschnitte_n2_o2_rohexport.txt` (unveraenderter LXCat-Export) |
| Modell / Rechnung | Eigene Python-Rechnung, **kein COMSOL**. Querschnitte aus der LXCat-Datenbank, Mittelung ueber eine Maxwell-Verteilung. |
| Erzeugt mit | `nu_m_plots.py` (liegt in `Documents/Python utilities/LXCat/`, ausserhalb des Repos), Funktion `fig_cross_sections()`. Hilfsmodule `lxcat_parse.py` und `nu_m_maxwell.py` im selben Ordner. |
| Frueherer Dateiname | `abb_A_querschnitte` |
| Stand der Daten | 18.11.2026 (Bilddatei), Daten abgerufen 07.11.2026 |

## Was zu sehen ist

Die Rohdaten hinter der Stossfrequenz. Zwei Teilbilder, N2 und O2, mit
den Impulsuebertragungsquerschnitten verschiedener LXCat-Datensaetze. Eine
senkrechte Markierung zeigt, wo die angenommene Elektronentemperatur von
4,5 eV liegt. Die Streuung zwischen den Datensaetzen ist die Begruendung
dafuer, dass `f_opt` spaeter als Bereich und nicht als Einzelwert angegeben
wird.

## Achsen und Kurven

- x: Elektronenenergie in eV, logarithmisch
- y: Impulsuebertragungsquerschnitt `sigma_m` in m^2, logarithmisch
- zwei Teilbilder nebeneinander: N2 und O2
- je Teilbild mehrere Datensaetze (Biagi elastisch, Phelps/IST-Lisbon effektiv)
- senkrechte Markierung bei `T_e` = 4,5 eV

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

Direkt aus dem LXCat-Export geparst. Die Auswahl der Datensaetze steht
in `nu_m_maxwell.py` in der Konstanten `SELECT`.

## Einschraenkungen

Die Abbildung existiert nur im Vortragsstil (grosse Schrift), weil
`nu_m_plots.py` keinen zweiten Stil kennt. Fuer die Arbeit muesste das Skript
um eine schmale Variante erweitert werden.

## Belege

Nach der Konvention in [`../BELEGE.md`](../BELEGE.md).

| Angabe | Beleg |
|---|---|
| Zahlenwerte | `Tabellen/lxcat_querschnitte_n2_o2_rohexport.txt`, Blockauswahl in `nu_m_maxwell.py`, Konstante `SELECT` |
| Achsen, Farben, Kurvenauswahl | `nu_m_plots.py`, Funktion `fig_cross_sections()` |
| Einordnung und Randbedingungen | Kopf des LXCat-Exports (Datenbanken, Abrufdatum, Zitierpflicht) |
| Eigene Rechnung | keine |
