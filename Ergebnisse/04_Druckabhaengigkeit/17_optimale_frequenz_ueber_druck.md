# 17 — Optimale Frequenz ueber dem Druck, geschlossene Form gegen Modell

**Bilddateien.** `Abbildungen/17_optimale_frequenz_ueber_druck.pdf` (Original) und `17_optimale_frequenz_ueber_druck.png` (daraus mit `pdftoppm -r 300` erzeugt, weil kein PNG vorlag).

| Groesse | Wert |
|---|---|
| Thema-Ordner | `04_Druckabhaengigkeit` |
| Datengrundlage | `Tabellen/ohmscher_restverlust_ueber_druck_und_frequenz.txt` |
| Modell / Rechnung | Vergleich der geschlossenen Form mit drei Modellpunkten. Geometrie v11 (erschlossen). |
| Erzeugt mit | unbekannt |
| Frueherer Dateiname | `abb19_fopt_druck` |
| Stand der Daten | 19.11.2026 |

## Was zu sehen ist

Die Optimumsfrequenz aus Abbildung 16, aufgetragen ueber dem Druck,
zusammen mit der analytischen Vorhersage. Die Gerade im
doppeltlogarithmischen Auftrag bestaetigt `f_opt` proportional zu `p`. Zur
Orientierung sind die drei ISM-Frequenzen 13,56, 27,12 und 40,68 MHz als
waagerechte gepunktete Linien eingezeichnet — damit laesst sich ablesen, bei
welchem Druck welche zugelassene Frequenz die richtige waere.

## Achsen und Kurven

- x: Druck `p` in mbar, logarithmisch, 0,01 bis 0,04 mbar
- y: optimale Frequenz `f_opt` in MHz, logarithmisch, 5 bis ueber 40 MHz
- graue Gerade: geschlossene Form, `f_opt` proportional zu `p`
- gefuellte orange Punkte: Modellwerte bei 0,01 und 0,04 mbar
- offener orange Punkt: Modellwert bei 0,02 mbar, laut Legende "grobe
  Stuetzstellen"
- waagerechte gepunktete Linien: 13,56 / 27,12 / 40,68 MHz

## Festgehaltene Groessen

| Groesse | Wert |
|---|---|
| Geschlossene Form | `omega_opt` = `nu_m` * sqrt((2 - `alpha`) / `alpha`), mit `alpha` = 0,5 fuer den Skineffekt also `omega_opt` = sqrt(3) * `nu_m` — **belegt** in `../01_EM_Kopplung_und_Verluste/Tabellen/modellkennwerte_und_validierung.txt` |
| Warum proportional zu p | `nu_m` ist proportional zur Teilchendichte und damit zum Druck. Die Formel haengt weder von `n_e` noch von der Spulengeometrie ab — **belegt** in derselben Tabelle |
| Modellpunkte | **nicht belegt** — nur die 0,02-mbar-Stuetzstelle laesst sich gegen vorhandene Daten pruefen |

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

Drei Punkte auf einer Geraden. Dass der Zusammenhang linear ist, folgt
hier aus der Theorie und nicht aus den Daten — die drei Punkte belegen ihn,
widerlegen koennten sie ihn kaum.

Die Unterscheidung zwischen gefuellten und offenen Punkten ("grobe
Stuetzstellen") ist aus der Legende uebernommen; was genau sie trennt, ist
ohne die Quelle nicht zu sagen.

## Belege

Nach der Konvention in [`../BELEGE.md`](../BELEGE.md).

| Angabe | Beleg |
|---|---|
| Zahlenwerte | `Tabellen/ohmscher_restverlust_ueber_druck_und_frequenz.txt` |
| Achsen, Farben, Kurvenauswahl | **kein Skript bekannt.** Achsen und Legende **aus dem PDF abgelesen** |
| Einordnung und Randbedingungen | `../01_EM_Kopplung_und_Verluste/Tabellen/modellkennwerte_und_validierung.txt` (geschlossene Form); `../00_Modelle_und_Geometrie/Projektdokumente/rfn-plasmaleitfaehigkeit-herleitung.md` (f_opt proportional nu_m, Empfindlichkeiten) |
| Eigene Rechnung | Nachrechnung von f_opt = 1,8 nu fuer die drei Druecke: 8,17 / 16,33 / 32,67 MHz |
