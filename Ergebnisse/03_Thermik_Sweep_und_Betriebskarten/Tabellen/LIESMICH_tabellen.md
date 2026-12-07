# Tabellen zu Thermik-Sweep und Betriebskarten

Fuenf Dateien. Die vier `.txt` sind tabulatorgetrennt und tragen ihre
Erlaeuterung als Kommentarkopf (`#`) in sich selbst. Die beiden `.csv` haben
**keinen** Kopf — ihre Dokumentation steht ausschliesslich hier.

---

## `leistungsleiter_spulenstrom.txt`

| | |
|---|---|
| Original | `rfn_07_leistungsleiter_strom.txt` |
| Stand | 07.11.2026 |
| Zeilen | 25 Datenzeilen (5 Frequenzen × 5 Leistungsstufen) |
| Herkunft | **analytisch**, keine eigene Feldrechnung |
| Gehoert zu | Abbildung 10 |

Spulenstrom als Funktion der Eingangsleistung. `eta_k` und `P_met_ref` je
Frequenz stammen aus der EM-Reihe mit Aluminium-Unterring, der Rest folgt aus
der Leistungskette. Diese 25 Kombinationen sind zugleich der zweite Block des
41-Punkt-Sweeps.

Spalten: `f_MHz`, `sigma_p_Spm`, `eta_k`, `P_met_ref_W`, `P_in_W`, `P_ohm_W`,
`P_wand_W`, `I_spule_Aamp`, `I_spule_Aeff`.

---

## `bauteiltemperaturen_sweep_33_punkte.txt`

| | |
|---|---|
| Original | `rfn_09_thermik_sweep33.txt` |
| Stand | 10.11.2026 |
| Zeilen | 33 gueltige von 41 gerechneten |
| Herkunft | COMSOL `Spule_test_15_thermik.mph`, Studie 3, Lauf 06.11. abends |
| Gehoert zu | Abbildungen 08, 11, 12, 13 |

**Die wichtigste Thermiktabelle.** Acht Frequenzpunkte bei 150 W plus die 25
Punkte der Leistungsleiter. Temperaturen in **Grad Celsius**, je Bauteil
Maximum und Mittelwert: Blende, Glas, Traeger, Dichtring, Ring oben, Spule,
Abdeckblech, Edelstahlring, Klemmring.

**Warum nur 33 von 41 Zeilen.** Die acht Zeilen der Ist-Zustand-Spalte sind
nicht enthalten. Alle 33 verbleibenden Zeilen sind in der Konfiguration des
neuen Designs: Aluminium-Unterring, `k_tr` = `k_st` = 160 W/(m K),
`h_anb` = 2000 W/(m^2 K), `h_kont` = 500 W/(m^2 K), `f_wand` = 0,22.

> **Praeziser, als es hier frueher stand.** Die acht Zeilen sind nicht
> etwa eine Edelstahl-Rechnung, die die Schliessprobe verfehlt hat.
> `rfn-sweep41-befund.md` weist nach, dass das Modell **elektrisch
> durchgaengig in der Aluminium-Konfiguration** war: das
> zurueckgerechnete `P_met_ref` trifft in jeder der acht Zeilen den
> Aluminium-Wert. Es ist dieselbe Elektrik, nur mit einem zu klein
> gewaehlten Spulenstrom gefahren — die geaenderten `k_tr`, `k_st` und
> `h_anb` wirkten korrekt, aber die Last stimmte nicht. Deshalb sind die
> Temperaturen dieser acht Zeilen unbrauchbar. Siehe Befund A4.

---

## `grenzleistung_weichlot_183C.txt`

| | |
|---|---|
| Original | `rfn_10_grenzleistung_weichlot.txt` |
| Stand | 10.11.2026 |
| Herkunft | lineare Interpolation, keine eigene Rechnung |
| Gehoert zu | keiner Abbildung mehr |

> **Das 183-Grad-Kriterium gilt weiterhin.** In `RFN_plot_results.py` steht
> als Kommentar, die Spulenenden wuerden hartgeloetet und das Kriterium
> entfalle. Die **juengere** Quelle widerspricht: die
> `ABEP_Gesamtzusammenfassung.md` vom 28.11.2026 fuehrt „Verbindung an den
> Spulenenden: hartloeten, crimpen oder schweissen statt Weichlot" als
> **offenen** Hardwarepunkt mit leerer Checkbox, und die v13-Ergebnisse vom
> 26.11. rechnen die Grenzleistung weiterhin gegen 183 Grad C. Die
> Hartloetung ist also ein Vorschlag, keine getroffene Entscheidung.
> Siehe Befund C3.
>
> Die zugehoerige Abbildung (frueher `abb12`) ist dennoch entfallen; den
> Grund nennt der Quelltext. Die Tabelle selbst ist damit **nicht** Archiv,
> sondern weiterhin die Grundlage der Leistungsgrenze.

Interpoliert wurde zwischen den gerechneten Stuetzstellen 40, 60, 90, 120 und
150 W. Spalte `Herkunft` sagt je Zeile, ob der Wert interpoliert ist oder
unterhalb des Messbereichs liegt.

> **Die Zahlen sind eher optimistisch.** `sigma_p` ist ueber die ganze
> Leistungsleiter festgehalten, obwohl die Elektronendichte mit der
> absorbierten Leistung waechst. Bei kleiner Leistung ist der noetige Strom
> real groesser und die Spule heisser als gerechnet. Das Audit nennt das die
> schwerwiegendste offene Annahme. Siehe Befund A6.

Aus `rfn-thermik-frequenzreihe-ergebnis.md` gehoert dazu der Satz, der die
Tabelle erst einordnet: **der Auslegungsfall von 150 W ist mit der
damaligen Loetstelle bei keiner Frequenz erreichbar gewesen.** Der Wechsel
von 4 auf 13,56 MHz verdoppelt die nutzbare Leistung immerhin fast.

---

## `betrieb_bei_geregelter_plasmaleistung.txt`

| | |
|---|---|
| Original | `rfn_11_regelung_plasmaleistung.txt` |
| Stand | 10.11.2026 |
| Herkunft | abgeleitet aus demselben Sweep, **ohne** neue Rechnung |
| Gehoert zu | Abbildung 14 |

Betrieb bei geregelter Plasmaleistung statt fester Spulenleistung.
`R_plasma` = 2·`P_plasma`/I² und `R_metall` = 2·`P_metall`/I² sind
stromunabhaengig und aus den 150-W-Zeilen bestimmt; daraus
`I_Spule` = sqrt(2·`P_plasma`/`R_plasma`) als Amplitude. Die
Spulentemperatur folgt durch lineare Interpolation entlang der gerechneten
Leistungsleiter.

---

## `nachtsweep_druckvariation_rohdaten.csv`

| | |
|---|---|
| Original | `rfn_16_nachtsweep_rohdaten.csv` |
| Stand | 19.11.2026 |
| Zeilen | 136 Rechenpunkte — **32 Vorlauf bei 0,04 mbar + 104 Nachtsweep** |
| Trennzeichen | **Komma**, kein Tabulator, **kein Kommentarkopf** |
| Herkunft | COMSOL-Nachtsweep 18./19.11.2026, Geometrie v11, Aluminium-Unterring |
| Vollstaendige Doku | `../../00_Modelle_und_Geometrie/nachtsweep_simulationsdaten_uebersicht_original.md` und `nachtsweep_konstanten_und_formeln.json` |
| Gehoert zu | Abbildung 15, und als Quelle fuer 16–18 |

Der einzige Datensatz, der den **Druck mitfaehrt** (0,01 bis 0,1 mbar). Alle
uebrigen Tabellen sind bei 0,02 mbar festgehalten.

### Raster

- **Druecke:** 0,01 / 0,02 / 0,04 / 0,07 / 0,1 mbar
- **Frequenzen:** 4 / 6 / 8 / 10 / 12 / 13,56 / 16 / 20 / 24 / 27,12 / 33 /
  40,68 MHz
- Bei **0,04 mbar** zusaetzlich die vier Leistungsstufen 40 / 70 / 100 /
  150 W fuer 6, 8, 10, 13,56, 20, 27,12, 33 und 40,68 MHz (das ist der
  „Vorlauf")
- Der Nachtsweep selbst ist **stromgesteuert**, Ziel 75 und 150 W, Strom auf
  **14 A begrenzt** — 9 Zeilen sind dadurch gekappt

### Die Spalte `quelle` trennt zwei Laeufe

`vorlauf_0.04_mbar` (32 Zeilen) und `nachtsweep` (104 Zeilen). Das ist
wichtig: **beim Vorlauf stimmte `eta_k`**, dort sind `T_max_*` und
`Tkorr_*` identisch. Nur die 104 Nachtsweep-Zeilen sind von der
Lastkorrektur betroffen.

### Konstanten und Formeln

| Groesse | Wert |
|---|---|
| Konfiguration | Weg B, Aluminium-Unterring |
| `f_wand` | 0,22 (Worst Case) |
| `k_tr` = `k_st` | 160 W/(m K) |
| `h_anb` | 2000 W/(m² K) — groesste Einzelunsicherheit der Thermik |
| `sigma_vak` | 0,5 S/m |
| `I_ref` | 5 A Amplitude |
| Stromgrenze | 14 A (nur Nachtsweep) |
| `T_Umg` | 293,15 K — **Annahme bei der Auswertung**, nicht im Modell geprueft |
| Plasmabasis bei 0,02 mbar | `n_e` = 3,5e17 1/m³, `T_e` = 4,5 eV, `T_g` = 430 K |

**Plasmaleitfaehigkeit** (Drude, an acht 0,04-mbar-Werte angepasst,
Abweichung hoechstens 0,06 S/m):

    nu      = 453,74 · p                        [MHz, p in mbar]
    sigma_p = (3,4604 / p) · nu² / (nu² + f²)   [S/m, f in MHz]

Nachgerechnet: bei 0,02 mbar und 4 MHz liefert die Formel 144,87 S/m, genau
den Wert der CSV.

**Ersatzmodell fuer den Kopplungsgrad** (trifft die gemessenen `eta` bei
0,04 mbar auf 0,4 Prozentpunkte):

    rho = 9,04 · nu · f^(2−0,463) / (f² + nu²),    eta = rho / (1 + rho)

**Optimum:** `f_opt` ≈ 1,8 · `nu`. Bestaetigt durch die Daten — 8 MHz bei
0,01, 16 bei 0,02, 33 bei 0,04 mbar.

**Stromtreiber:** `I` = `I_ref`·sqrt((1−`eta_k`)·`P_in`/`P_met_ref`). Mit
`eta_k` = 0,88 und `P_met_ref` = 1,9732 W wurde der Nachtsweep als
`P_in` = 0,65773·`I²` gefahren.

**Leistungsbilanz:** alle EM-Leistungen gehen mit `I²`, `eta` ist
stromunabhaengig, `P_ohm` = (1−`eta`)·`P_ges`. Schliessprobe 0,003 %.

### Die wichtigste Regel zu dieser Datei

> **Nur die `Tkorr_*`-Spalten benutzen. Nie die `T_max_*`- oder
> `T_mit_*`-Spalten.**
>
> Das Thermikmodell hat die Plasmaleistung im Nachtlauf als `eta_k`·`P_in`
> mit dem Standardwert `eta_k` = 0,88 angesetzt statt aus dem EM-Ergebnis.
> Die Waermelast war damit falsch. Erkennbar daran, dass bei 14 A fuer
> 0,02 / 0,04 / 0,07 / 0,1 mbar viermal **exakt** 523,3 K Glasmaximum
> herauskommt, obwohl die echte Plasmaleistung 28 bis 114 W ueberstreicht.
> Die Rohspalten sind ein Artefakt.
>
> Die `Tkorr_*`-Spalten sind nachtraeglich per Regression ueber alle 136
> Punkte auf die echte Last umgerechnet. Eingangsgroessen der Regression:
> Plasmalast, Kupfer- und Randverluste, Frequenz. Kreuzvalidierungsfehler:
> 1,2 K am Glas, 3,4 K an der Spule, hoechstens 0,2 K fuer Dichtring, Blende
> und Klemmring.
>
> **Als Pruefung fuer kuenftige Sweeps:** haengt ein Bauteilmaximum bei
> festem Strom ueberhaupt nicht vom Druck ab, stimmt die Waermelast nicht.

### Spalten

| Spalte | Bedeutung |
|---|---|
| `quelle` | immer `nachtsweep` |
| `p_mbar` | Druck, 0,01 / 0,02 / 0,04 / 0,07 / 0,1 mbar |
| `f_MHz` | Frequenz, 4 bis 40,68 MHz |
| `sigma_p_S_m` | Plasmaleitfaehigkeit, passend zu `p` **und** `f` |
| `I_A` | Spulenstrom, Amplitude |
| `P_pl_W` | Plasmaleistung |
| `P_Cu_W` | Verlust in der Kupferspule |
| `P_Rand_W`, `P_Rand_BC_W` | Randverluste, zwei Auswertungen |
| `P_ges_W` | Gesamtleistung |
| `eta_gemessen` | Kopplungsgrad aus der Feldloesung |
| `P_ohm_W` | ohmscher Restverlust |
| `Q_thermisch_W` | Waermelast, die in die Thermik eingespeist wurde |
| `T_max_*_K`, `T_mit_*_K` | **Artefakt, nicht verwenden** (siehe oben) |
| `Tkorr_max_*_K`, `Tkorr_mit_*_K` | **die gueltigen Temperaturen**, in Kelvin |

Bauteile jeweils: Blende, Glas, Traeger, Dichtring, Ring_oben, Spule,
Abdeckblech, Edelstahlring, Klemmring.

### Zwei Befunde, die man kennen muss

**Die Spulentemperatur haengt echt von `f`, `I` *und* `p` ab.** Bei gleicher
Frequenz und nahezu gleichem Strom (unter 4 Prozent Unterschied), aber
verschiedenem Druck, bleiben im Median 4 K und maximal 38 K Differenz. Eine
Karte T(f, I) ist deshalb mehrdeutig. Glas und Dichtring haengen dagegen
praktisch nur an `P_in` (Glas 531 bis 546 K ueber die rund 150-W-Punkte,
Dichtring hoechstens 377 K).

**Der heisseste Punkt liegt nicht bei voller Leistung.** 0,1 mbar, 8 MHz,
14 A bringen nur 128,7 W ins Plasma, die Spule erreicht aber 641,5 K — mehr
als jeder 150-W-Punkt (hoechstens 615,3 K). Ursache ist die Stromgrenze bei
schlechter Kopplung. Betriebskarten deshalb ueber `I` aufspannen, nicht ueber
`P_in`.

---

## `nachtsweep_druckvariation_interpoliert_75_150W.csv`

| | |
|---|---|
| Original | `rfn_16_nachtsweep_interpoliert_75_150W.csv` |
| Stand | 19.11.2026 |
| Trennzeichen | **Komma**, **kein Kommentarkopf** |
| Herkunft | aus den Rohdaten interpoliert, keine eigene Rechnung |
| Gehoert zu | keiner Abbildung — Zwischenergebnis |

Der Nachtsweep faehrt feste Stroeme, nicht feste Leistungen. Diese Datei
rechnet ihn auf zwei Zielleistungen um, 75 W und 150 W, damit er mit den
uebrigen Tabellen vergleichbar wird. Enthaelt **nur** `Tkorr_*`-Spalten, die
Artefaktspalten sind hier gar nicht erst uebernommen.

### Spalten mit Besonderheiten

| Spalte | Bedeutung |
|---|---|
| `P_ziel_W` | Zielleistung, 75 oder 150 W |
| `I_A_skaliert` | der dafuer noetige Strom, aus der I²-Skalierung |
| `n_Stuetzstellen` | wieviele gerechnete Punkte dahinterstehen (meist 2) |
| `Pges_min_W`, `Pges_max_W` | die Spanne, die tatsaechlich gerechnet wurde |
| `status` | **wichtig zum Filtern**, siehe unten |

Werte der Spalte `status`:

- `interpoliert` — die Zielleistung liegt zwischen gerechneten Punkten,
  belastbar
- `extrapoliert_<x>prozent` — ueber den gerechneten Bereich hinaus
  verlaengert, die Zahl nennt um wieviel. Werte bis etwa 1 Prozent sind
  unkritisch, die Datei enthaelt aber auch Zeilen mit ueber 5 Prozent
- `nicht_erreichbar` — die Zielleistung ist bei diesem Druck und dieser
  Frequenz nicht erreichbar; die Temperaturspalten sind **leer**

Vor jeder Auswertung nach `status` filtern. Leere Temperaturfelder nicht als
Null lesen.
