# Tabellen zur Druckabhaengigkeit

Eine Datei, tabulatorgetrennt, Kommentarzeilen beginnen mit `#`.

---

## `ohmscher_restverlust_ueber_druck_und_frequenz.txt`

| | |
|---|---|
| Stand | Daten 19.11.2026, Tabelle abgeleitet 28.11.2026 |
| Zeilen | 60 (5 Druecke × 12 Frequenzen) |
| Herkunft | abgeleitet aus dem Nachtsweep, **keine** eigene Rechnung |
| Gehoert zu | Abbildungen 16, 17, 18 |

`P_ohm` = (1 − `eta`) · `P_ziel`, mit `eta` aus dem COMSOL-Nachtsweep vom
18./19.11.2026. Die Tabelle fasst zusammen, was in
`../../03_Thermik_Sweep_und_Betriebskarten/Tabellen/`
`nachtsweep_druckvariation_interpoliert_75_150W.csv` verstreut steht, weil
die Druckabhaengigkeit dort schwer abzulesen ist.

**Geprueft:** alle 60 Werte der 150-W-Spalte stimmen mit Abschnitt 7 von
`../../00_Modelle_und_Geometrie/nachtsweep_simulationsdaten_uebersicht_original.md`
ueberein, Abweichung unter 0,06 W (Rundung).

### Die Optima

| Druck | bestes `f` | `P_ohm` bei 150 W |
|---|---|---|
| 0,01 mbar | 8 MHz | 11,65 W |
| 0,02 mbar | 16 MHz | 8,61 W |
| 0,04 mbar | 33 MHz | 6,32 W |
| 0,07 mbar | ≥ 40,68 MHz | 5,09 W |
| 0,10 mbar | ≥ 40,68 MHz | 4,98 W |

Bei 0,07 und 0,1 mbar liegt das Optimum **ausserhalb** des gerechneten
Bereichs — 40,68 MHz ist dort nur der beste gerechnete Punkt, nicht das
Minimum.

Die geschlossene Naeherung lautet `f_opt` ≈ 1,8 · `nu` mit
`nu` = 453,74 · `p`. Nachgerechnet: 8,17 / 16,33 / 32,67 MHz fuer 0,01 /
0,02 / 0,04 mbar — passt zu den diskreten Optima oben.

### Warnung zu den status-Spalten

14 der 120 Zielwerte sind `nicht_erreichbar`: an der Stromgrenze von 14 A
abgeregelt, vor allem 4 bis 8 MHz bei 0,07 und 0,1 mbar. Bei 4 MHz liefern
14 A je nach Druck nur 82 W (0,04 mbar), 55 W (0,07) oder 43 W (0,1).

Bei diesen Zeilen steht trotzdem ein `P_ohm`, weil es allein aus `eta`
folgt — der Betriebspunkt ist mit diesem Aufbau aber nicht fahrbar. 48 der
120 Zielwerte sind bis 7,9 Prozent extrapoliert.

### Modellgrenzen

Diese gelten fuer die ganze Tabelle und stehen auch im Dateikopf:

- `sigma_p` bei **0,01 und 0,1 mbar ist nur hochgerechnet**, nicht
  gerechnet. Der Drude-Fit stuetzt sich auf acht Werte bei 0,04 mbar
  (`sigma_DC` ∝ 1/`p`, `nu` ∝ `p`).
- `n_e`, `T_e` und `T_g` sind ueber Leistung **und** Druck fest angesetzt.
  Laut Quelldokument die groesste Modellschwaeche: real steigt `n_e` mit
  der Leistung, dann waeren die Kurven bei kleiner Leistung zu optimistisch.
- `P_met_ref` haengt ebenfalls vom Druck ab. Deshalb lagen die
  Zielleistungen des Nachtsweeps −11,5 bis +5 Prozent neben Plan.
