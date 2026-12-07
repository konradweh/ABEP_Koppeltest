# 16 — Ohmscher Restverlust ueber der Frequenz, drei Druecke im Vergleich

**Bilddateien.** `Abbildungen/16_ohmscher_restverlust_ueber_frequenz_je_druck.pdf` (Original) und `16_ohmscher_restverlust_ueber_frequenz_je_druck.png` (daraus mit `pdftoppm -r 300` erzeugt, weil kein PNG vorlag).

| Groesse | Wert |
|---|---|
| Thema-Ordner | `04_Druckabhaengigkeit` |
| Datengrundlage | `Tabellen/ohmscher_restverlust_ueber_druck_und_frequenz.txt` |
| Modell / Rechnung | COMSOL-Nachtsweep 18./19.11.2026, Geometrie v11, Aluminium-Unterring |
| Erzeugt mit | unbekannt |
| Frueherer Dateiname | `abb18_druck_pohm` |
| Stand der Daten | 19.11.2026 |

## Was zu sehen ist

Derselbe ohmsche Restverlust wie in Abbildung 02, aber fuer drei
Druecke nebeneinander. Die Kernaussage: das Verlustminimum wandert mit dem
Druck. Bei 0,01 mbar liegt es bei 8,0 MHz, bei 0,02 mbar bei 17,2 MHz und bei
0,04 mbar bei 32,7 MHz. Die Optimumsfrequenz ist also naeherungsweise
proportional zum Druck.

## Achsen und Kurven

- x: Frequenz `f` in MHz, logarithmisch, Ticks wie in den uebrigen Bildern
- y: ohmscher Restverlust `P_ohm` in W, linear, etwa 5 bis 40 W
- gruen/Kreise: 0,01 mbar, Optimum bei 8,0 MHz
- orange/Quadrate: 0,02 mbar, Optimum bei 17,2 MHz
- violett/Dreiecke: 0,04 mbar, Optimum bei 32,7 MHz
- gepunktete senkrechte Linien in der jeweiligen Kurvenfarbe an den Optima

## Festgehaltene Groessen

| Groesse | Wert |
|---|---|
| Spulenleistung | `P_in` = 150 W |
| Konfiguration | neues Design, Aluminium-Unterring ("Weg B") |
| Gas | Luft |
| Geometrie | v11 |
| Plasmabasis bei 0,02 mbar | `n_e` = 3,5e17 1/m^3, `T_e` = 4,5 eV, `T_g` = 430 K — ueber Leistung **und** Druck fest angesetzt |
| Plasmaleitfaehigkeit | `nu` = 453,74·`p` [MHz], `sigma_p` = (3,4604/`p`)·`nu`²/(`nu`²+`f`²) [S/m] |
| Wandanteil | `f_wand` = 0,22 |
| Referenzstrom | `I_ref` = 5 A Amplitude |
| Stromgrenze | 14 A |

## Wie es entstanden ist

**Herkunft seit dem 28.11.2026 belegt.** Lange war zu dieser Abbildung weder
ein Skript noch eine Datendatei auffindbar. Inzwischen liegen die
Quelldokumente des erzeugenden Chats vor:
`../00_Modelle_und_Geometrie/nachtsweep_simulationsdaten_uebersicht_original.md`
und `nachtsweep_konstanten_und_formeln.json`. Damit sind Modell, Konstanten
und Formeln dokumentiert, und die Zahlen stehen in
`Tabellen/ohmscher_restverlust_ueber_druck_und_frequenz.txt`.

Das **erzeugende Skript** fehlt weiterhin. Die Abbildung selbst ist ad hoc
ausserhalb von Claude Code entstanden; sie traegt nicht den Fusszeilen-Stil
der uebrigen Bilder, nutzt aber dieselbe Okabe-Ito-Palette und STIX-Schrift.
Zum Neuerzeugen reicht die Tabelle aus.

## Einschraenkungen

### Die 17,2-MHz-Marke im Bild ist veraltet

Die drei Optimumswerte im Bild (8,0 / 17,2 / 32,7 MHz) stammen aus den
Beschriftungen. Zwei davon passen zu den heutigen Daten, einer nicht:

| Druck | Marke im Bild | Optimum aus der Tabelle | `f_opt` ≈ 1,8·`nu` |
|---|---|---|---|
| 0,01 mbar | 8,0 MHz | 8 MHz | 8,17 MHz |
| **0,02 mbar** | **17,2 MHz** | **16 MHz** | **16,33 MHz** |
| 0,04 mbar | 32,7 MHz | 33 MHz | 32,67 MHz |

17,2 MHz ist der Wert aus der **alten** EM-Frequenzreihe vom 07.11.
(`../01_EM_Kopplung_und_Verluste/Tabellen/`
`em_frequenzreihe_aluminium_unterring_150W.txt`, siehe auch Abbildung 02).
Die 0,02-mbar-Kurve dieses Bildes stammt also offenbar aus der aelteren
Reihe, waehrend 0,01 und 0,04 mbar aus der Druckarbeit kommen. Passend dazu
weicht auch der 4-MHz-Wert leicht ab: 18,0 W im Bild gegen 17,81 W in der
neuen Tabelle.

**Beim Neuplotten auf 16 MHz korrigieren** und alle fuenf Druecke aus einer
Quelle nehmen.

### Weitere Vorbehalte

- Die Minima sind flach und die Stuetzstellen grob; die Optimumsfrequenz hat
  entsprechend Spiel.
- `sigma_p` ist bei 0,01 mbar **nur hochgerechnet**, nicht gerechnet. Der
  Drude-Fit stuetzt sich auf acht Werte bei 0,04 mbar.
- Das Bild zeigt nur drei der fuenf gerechneten Druecke. 0,07 und 0,1 mbar
  stehen in der Tabelle und fehlen in der Abbildung.
- `n_e` ist ueber Leistung und Druck fest angesetzt — laut Quelldokument die
  groesste Modellschwaeche.

## Belege

Nach der Konvention in [`../BELEGE.md`](../BELEGE.md).

| Angabe | Beleg |
|---|---|
| Zahlenwerte | `Tabellen/ohmscher_restverlust_ueber_druck_und_frequenz.txt` |
| Achsen, Farben, Kurvenauswahl | **kein Skript bekannt.** Achsen, Kurvenfarben und Markenbeschriftungen sind von mir **aus dem PDF abgelesen**, nicht aus Quelltext |
| Einordnung und Randbedingungen | `../00_Modelle_und_Geometrie/nachtsweep_simulationsdaten_uebersicht_original.md`, Abschnitt 7 (P_ohm-Tabelle ueber Druck und Frequenz) |
| Eigene Rechnung | die Tabelle selbst (aus der interpolierten CSV abgeleitet, gegen Abschnitt 7 geprueft); der Vergleich der drei Optimumswerte, der die veraltete 17,2-MHz-Marke aufdeckt |
