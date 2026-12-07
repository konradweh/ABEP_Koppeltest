# 18 — Ohmscher Restverlust ueber dem Druck bei den drei ISM-Festfrequenzen

**Bilddateien.** `Abbildungen/18_ohmscher_restverlust_ueber_druck_bei_ism_frequenzen.pdf` (Original) und `18_ohmscher_restverlust_ueber_druck_bei_ism_frequenzen.png` (daraus mit `pdftoppm -r 300` erzeugt, weil kein PNG vorlag).

| Groesse | Wert |
|---|---|
| Thema-Ordner | `04_Druckabhaengigkeit` |
| Datengrundlage | `Tabellen/ohmscher_restverlust_ueber_druck_und_frequenz.txt` |
| Modell / Rechnung | COMSOL, elektromagnetische Loesung, Geometrie v11, Aluminium-Unterring (erschlossen). |
| Erzeugt mit | unbekannt |
| Frueherer Dateiname | `abb20_festfrequenz_druck` |
| Stand der Daten | 19.11.2026 |

## Was zu sehen ist

Die praktische Konsequenz aus Abbildung 17. Weil nur die ISM-Frequenzen
zugelassen sind, laesst sich `f_opt` nicht frei waehlen — man nimmt eine feste
Frequenz und faehrt den Druck. Aufgetragen ist der Restverlust ueber dem
Druck fuer 13,56, 27,12 und 40,68 MHz. Unterhalb von etwa 0,023 mbar ist
13,56 MHz die beste Wahl, oberhalb davon die hoeheren Frequenzen. Die
gepunktete senkrechte Linie markiert diesen Gleichstand.

## Achsen und Kurven

- x: Druck `p` in mbar, logarithmisch, 0,01 bis 0,04 mbar
- y: ohmscher Restverlust `P_ohm` in W, linear, etwa 6 bis 20 W
- hellblau/Kreise: 13,56 MHz
- orange/Quadrate: 27,12 MHz
- dunkelgrau/Dreiecke: 40,68 MHz
- gepunktete senkrechte Linie mit Beschriftung: Gleichstand bei etwa
  0,023 mbar

## Festgehaltene Groessen

| Groesse | Wert |
|---|---|
| Spulenleistung | `P_in` = 150 W (erschlossen, konsistent mit Abbildung 16) |
| Frequenzen | 13,56 / 27,12 / 40,68 MHz, die drei ISM-Baender |
| Konfiguration | neues Design, Aluminium-Unterring (erschlossen) |
| Geometrie | v11 (erschlossen) |
| Datenpunkte | **nicht belegt** — nur drei Druecke je Kurve |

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

Nur drei Druckstuetzstellen je Kurve, dazwischen gerade Verbindungen.
Der angegebene Gleichstand bei 0,023 mbar ist aus diesen geraden Stuecken
abgelesen, nicht aus einer dichteren Rechnung. Die Zahl taugt zur
Orientierung, nicht als Auslegungsgrenze.

## Belege

Nach der Konvention in [`../BELEGE.md`](../BELEGE.md).

| Angabe | Beleg |
|---|---|
| Zahlenwerte | `Tabellen/ohmscher_restverlust_ueber_druck_und_frequenz.txt` |
| Achsen, Farben, Kurvenauswahl | **kein Skript bekannt.** Achsen, Farben und die Gleichstandsmarke **aus dem PDF abgelesen** |
| Einordnung und Randbedingungen | `ABEP_Gesamtzusammenfassung.md`, Abschnitt *Druck und Stossquerschnitt* (Gleichstand 13,56 gegen 27,12 MHz bei etwa 0,023 mbar) |
| Eigene Rechnung | keine |
