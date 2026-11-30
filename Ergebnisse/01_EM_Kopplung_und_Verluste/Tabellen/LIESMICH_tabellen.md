# Tabellen zu EM-Kopplung und Verlusten

Alle fuenf Dateien sind tabulatorgetrennt, Kommentarzeilen beginnen mit `#`.
Jede traegt ihre Erlaeuterung bereits als Kopf in sich selbst — hier steht,
wie sie zusammenhaengen und worauf zu achten ist.

Gemeinsam fuer alle: Luft bei **0,02 mbar**, Geometrie **v11**, die
Plasmaleitfaehigkeit `sigma_p` gehoert jeweils zur Frequenz derselben Zeile
und ist kein freier Parameter.

---

## `em_frequenzreihe_edelstahl_unterring_150W.txt`

| | |
|---|---|
| Original | `rfn_01_em_frequenzreihe_ist.txt` |
| Stand | 07.11.2026 |
| Zeilen | 8 Frequenzpunkte |
| Konfiguration | Ist-Zustand, Edelstahl-Unterring |
| Gehoert zu | Abbildungen 01, 02, 03, 04 |

Acht **direkte** COMSOL-Laeufe an den zusammengehoerigen (`f`,
`sigma_p`)-Paaren, keine Interpolation. Enthaelt neben `eta_k` auch
Spulenspannung und Induktivitaet.

> **Eine Spalteneinschraenkung steht im Dateikopf und sei hier wiederholt:**
> `P_Cu` und `P_Raender` stammen aus dem Sweep-Lauf vom 05.11. Ihre Summe
> weicht bei einigen Frequenzen von `P_ohm` ab, weil dieser Lauf noch mit
> einem `P_met_ref` aus einer anderen Geometrie gerechnet wurde.
> **`eta_k`, `P_ohm`, `U` und `L` sind davon nicht betroffen** und koennen
> ohne Vorbehalt verwendet werden.

---

## `em_frequenzreihe_aluminium_unterring_150W.txt`

| | |
|---|---|
| Original | `rfn_02_em_frequenzreihe_alu.txt` |
| Stand | 07.11.2026 |
| Zeilen | 8 Frequenzpunkte, dieselben Frequenzen wie oben |
| Konfiguration | neues Design, Aluminium-Unterring |
| Gehoert zu | Abbildungen 01, 02, 03 — und als Beleg zu 16 |

Die zweite Sweep-Reihe, Aluminium statt Edelstahl am Unterring. Die beiden
letzten Spalten (`d_eta_Prozentpunkte`, `d_P_ohm_Prozent`) sind bereits der
fertige Vergleich gegen den Ist-Zustand: Aluminium gewinnt 2,0 bis 4,3
Prozentpunkte Kopplungsgrad und senkt den Restverlust um 15 bis 24 Prozent.

Validierung: `P_met_ref` bei 4 MHz ist am 06.11. im Modell nachgemessen und
mit 1,968 W gegen den Tabellenwert 1,9732 W bestaetigt worden, also 0,3
Prozent Abweichung.

Diese Tabelle ist zugleich der Beleg dafuer, dass die 0,02-mbar-Kurve in
Abbildung 16 bei 150 W und im neuen Design gerechnet wurde.

---

## `metallverlust_nach_bauteil_4MHz.txt`

| | |
|---|---|
| Original | `rfn_03_verlustaufteilung_4mhz.txt` |
| Stand | 07.11.2026 |
| Konfiguration | Ist-Zustand, Edelstahl-Unterring, 4 MHz |
| Gehoert zu | Abbildung 05 |

Getrennte Impedanz-Randbedingung je Metall, ausgewertet bei `I_ref` = 5 A
Amplitude. Die Summe 2,5340 W entspricht dem `P_met_ref` der Ist-Reihe bei
4 MHz (2,5327 W).

Die Spalte `Anteil_Prozent` ist **stromunabhaengig**, weil alle Verluste mit
I² skalieren. Die Spalte `P_W_bei_Iref_5A` gilt dagegen nur bei genau diesem
Referenzstrom.

Gilt fuer 4 MHz. Bei 40,68 MHz traegt der Edelstahlring allein rund 45
Prozent statt der hier ausgewiesenen 29,8 Prozent.

---

## `leistungsbilanz_sweep_33_punkte.txt`

| | |
|---|---|
| Original | `rfn_08_sweep41_leistungsbilanz.txt` |
| Stand | 10.11.2026 |
| Zeilen | 33 gueltige von 41 gerechneten |
| Herkunft | COMSOL `Spule_test_15_thermik.mph`, Studie 3, Lauf 06.11. abends |
| Konfiguration | durchgaengig Aluminium-Unterring |
| Gehoert zu | Abbildungen 06, 07 |

Die Leistungs- und Widerstandsseite des 41-Punkt-Sweeps; die
Temperaturseite derselben Zeilen liegt in
`../../03_Thermik_Sweep_und_Betriebskarten/Tabellen/`
`bauteiltemperaturen_sweep_33_punkte.txt`.

Enthaelt acht Frequenzpunkte bei 150 W und die 25 Punkte der
Leistungsleiter. Die acht Zeilen der Ist-Zustand-Spalte sind **nicht**
enthalten: sie haben die Schliessprobe nicht bestanden und gehoeren ins
Edelstahl-Modell.

Zwei unabhaengige Proben laufen mit, beide ueber alle 33 Zeilen unter 0,1
Prozent:

- **Schliessfehler** — `P_Cu` + `P_Raender` gegen `P_ohm` = (1−`eta_k`)·`P_in`
- **Bilanzfehler** — `P_plasma` + `P_Cu` + `P_Raender` gegen `P_in`

Die Spalte `R_Cu_Ohm` ist die Grundlage der Skineffekt-Anpassung in
Abbildung 06.

---

## `modellkennwerte_und_validierung.txt`

| | |
|---|---|
| Original | `rfn_06_modellkennwerte.txt` |
| Stand | 07.11.2026 |
| Herkunft | zusammengefasst aus Netzstudie, Impedanzauswertung und analytischer Herleitung |
| Gehoert zu | keiner einzelnen Abbildung — Nachschlagetabelle |

Die Kennzahlen, auf die mehrere Abbildungen sich berufen. Format:
`Groesse` / `Wert` / `Bemerkung`.

Darin unter anderem:

| Groesse | Wert |
|---|---|
| Induktivitaet der Spule | 1,47 uH (faellt ueber den Bereich von 1,489 auf 1,338) |
| Gesamtwiderstand Spulenkreis | 167,3 mOhm |
| Proximity-Faktor | 2,28 ± 0,05, Richardson-Extrapolation ueber zwei Netzstufen |
| Optimum `P_ohm`, numerisch | 15,1 MHz |
| Optimum `P_ohm`, geschlossene Form | 15,8 MHz |

**Die geschlossene Form fuer das Optimum** — sie wird in Abbildung 17
gebraucht:

    omega_opt = nu_m · sqrt((2 − alpha) / alpha)

mit `alpha` = 0,5 fuer den Skineffekt also `omega_opt` = sqrt(3) · `nu_m`.
Sie haengt **weder von `n_e` noch von der Spulengeometrie ab**. Daraus folgt
unmittelbar, dass `f_opt` proportional zum Druck ist.

Die Differenz zwischen 15,1 und 15,8 MHz ist ein brauchbares Mass fuer die
Unsicherheit der Optimumsablesung aus acht Stuetzstellen.
