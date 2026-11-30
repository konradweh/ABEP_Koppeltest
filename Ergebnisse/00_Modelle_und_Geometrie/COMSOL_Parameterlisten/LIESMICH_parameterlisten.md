# Die eingesetzten COMSOL-Parameterlisten

Das sind die **Rechenanweisungen**, nicht die Ergebnisse: jede Datei ist eine
Liste festgelegter Parameterkombinationen, die so in COMSOL unter
*Festgelegte Kombinationen* eingetragen wurde. Damit laesst sich jeder Lauf
nachvollziehen und wiederholen.

Format: Prozentzeichen leitet Kommentare ein, danach je Parameter eine Zeile
mit allen Werten, durch Leerzeichen getrennt. Die Spaltenreihenfolge ist
ueber alle Parameter dieselbe — Spalte *n* jeder Zeile gehoert zum selben
Rechenpunkt.

Alle Listen gehoeren zu **Weg B, Aluminium-Unterring, Geometrie v11**.

---

## Uebersicht

| Datei | Punkte | Was |
|---|---|---|
| `liste_36_kombinationen_tmax_spule_3_druecke.txt` | 36 | Planungsliste, aelter, eigenes Druckraster |
| `liste_em_vorlauf_52_punkte_5_druecke.txt` | 52 | reiner EM-Vorlauf, misst `eta` und `P_met_ref` |
| `liste_vorlauf_004mbar_8freq_x_4leistungen.txt` | 32 | der Vorlauf bei 0,04 mbar, **mit** Thermik |
| `liste_nachtsweep_104_punkte.txt` | 104 | der eigentliche Nachtsweep |
| `liste_nachtsweep_104_punkte_sollwerte_und_kappung.txt` | 104 | Sollwerte dazu, nennt die gekappten Zeilen |

Die Punkte aus den beiden letzten Zeilen der Tabelle (32 + 104 = 136) sind
genau die 136 Zeilen in
`../../03_Thermik_Sweep_und_Betriebskarten/Tabellen/`
`nachtsweep_druckvariation_rohdaten.csv`. Die Spalte `quelle` dort trennt
sie.

---

## `liste_em_vorlauf_52_punkte_5_druecke.txt`

52 Punkte, fuenf Druecke (0,01 / 0,02 / 0,04 / 0,07 / 0,1 mbar) gegen bis zu
zwoelf Frequenzen. **Schritt 3 (Frequenz-Stationaer) ist ausgeschaltet** —
das ist ein reiner EM-Lauf ohne Thermik.

Der Zweck steht im Kopf: `eta_k`, `P_met_ref` und `P_in` bleiben konstant
auf den Standardwerten, **damit in jeder Zeile derselbe Strom von 15,102 A
fliesst**. Nur so sind die gemessenen `eta` ueber alle Druecke und
Frequenzen direkt vergleichbar.

`sigma_p` ist hier bereits aus der Drude-Formel eingesetzt:

    nu      = 453,74 · p                        [MHz, p in mbar]
    sigma_p = (3,4604 / p) · nu² / (nu² + f²)   [S/m, f in MHz]

Bei 0,04 mbar sind nur vier Frequenzen enthalten (4, 12, 16, 24 MHz) — die
uebrigen acht liefert die naechste Liste.

---

## `liste_vorlauf_004mbar_8freq_x_4leistungen.txt`

32 Punkte: acht Frequenzen (6, 8, 10, 13,56, 20, 27,12, 33, 40,68 MHz) mal
vier Leistungsstufen (40, 70, 100, 150 W), alle bei **0,04 mbar**.

Die wichtigste Liste, weil sie als einzige **selbstkonsistent** ist:

> `eta_k` = im EM-Vorlauf gemessener Kopplungsgrad, `P_met_ref` =
> (Spule + `intop_imp`) bei 15,102 A, umgerechnet auf `I_ref` = 5 A mit dem
> Faktor 1,9732/18.

Hier steht also in jeder Zeile der **echte** Kopplungsgrad, nicht der
Standardwert 0,88. Deshalb stimmt beim Vorlauf die Waermelast, und deshalb
sind `T_max_*` und `Tkorr_*` in den Rohdaten fuer diese 32 Zeilen identisch.
Diese 32 Punkte sind die Eichung, an der die Korrektur der uebrigen 104
haengt.

`eta_k` laeuft von 0,88025 bei 6 MHz auf 0,95785 bei 33 MHz,
`P_met_ref` von 2,4077 auf 6,0099 W.

---

## `liste_nachtsweep_104_punkte.txt`

104 Punkte: Zeilen 1–52 mit Ziel 150 W, Zeilen 53–104 mit Ziel 75 W, je
fuenf Druecke gegen bis zu zwoelf Frequenzen.

**Hier liegt der Fehler, der spaeter korrigiert werden musste.** Der Kopf
sagt es selbst:

> Stromgesteuert. `eta_k` und `P_met_ref` bleiben bei den **Standardwerten**,
> `P_in` dient nur als Stromvorgabe: `I` = 5 A · sqrt(0,12·`P_in`/1,9732).
> Die echte Leistung ist `P_pl` + Spule + `intop_imp` aus der Auswertung.
> Strom auf 14 A begrenzt.

`eta_k` steht in allen 104 Spalten auf 0,88 und `P_met_ref` auf 1,9732 W.
Fuer die **EM**-Auswertung ist das harmlos, weil die echten Leistungen
hinterher aus der Loesung integriert werden. Fuer die **Thermik** ist es
nicht harmlos: die nimmt `Q` = `eta_k`·`P_in` aus den Parametern und rechnet
damit mit einer falschen Last. Daher die nachtraegliche Regression, siehe
`../nachtsweep_simulationsdaten_uebersicht_original.md`, Abschnitt 6.

Auch zu beachten: **`p_mbar` ist nur ein Label-Parameter**, damit der Druck
in der Ergebnistabelle steht. Physikalisch wirkt der Druck ausschliesslich
ueber `sigma_p`.

---

## `liste_nachtsweep_104_punkte_sollwerte_und_kappung.txt`

Die Sollwert-Tabelle zum Nachtsweep, Spalten `Zeile`, `p_mbar`, `f_MHz`,
`Ziel_W`, `I_geschaetzt_A`, `P_gesamt_geschaetzt_W`, `gekappt`.

**Das ist die Datei, die sagt, welche Punkte die Zielleistung verfehlen.**
Neun Zeilen sind mit `ja` als gekappt markiert — dort stiess die
Stromvorgabe an die Grenze von 14 A:

| Zeile | p | f | Ziel | erreicht |
|---|---|---|---|---|
| 13 | 0,02 mbar | 4 MHz | 150 W | 125,3 W |
| 25 | 0,04 mbar | 4 MHz | 150 W | 78,1 W |
| 29 | 0,07 mbar | 4 MHz | 150 W | 52,5 W |
| 30 | 0,07 mbar | 6 MHz | 150 W | 100,7 W |
| 41 | 0,1 mbar | 4 MHz | 150 W | 41,6 W |
| 42 | 0,1 mbar | 6 MHz | 150 W | 77,2 W |
| 43 | 0,1 mbar | 8 MHz | 150 W | 124,3 W |
| 81 | 0,07 mbar | 4 MHz | 75 W | 52,5 W |
| 93 | 0,1 mbar | 4 MHz | 75 W | 41,6 W |

Immer bei **niedriger Frequenz und hohem Druck** — dort koppelt das Plasma
so schlecht, dass 14 A die Zielleistung nicht mehr aufbringen.

Nicht verwechseln mit den **14** Eintraegen `nicht_erreichbar` in der
interpolierten CSV: das sind Zielwerte, fuer die keine brauchbare Stuetzung
vorlag, waehrend hier die tatsaechlich gerechneten Zeilen gemeint sind.

---

## `liste_36_kombinationen_tmax_spule_3_druecke.txt`

36 Punkte, zwoelf Frequenzen mal drei Druecke — aber mit einem **anderen
Druckraster**: 0,02 / 0,05 / 0,1 mbar.

> **Diese Liste ist aelter als die uebrigen und gehoert nicht zum
> Nachtsweep.** Drei Hinweise darauf:
>
> 1. Das Druckraster 0,02 / 0,05 / 0,1 mbar passt zu keiner Ergebnisdatei;
>    der Nachtsweep faehrt 0,01 / 0,02 / 0,04 / 0,07 / 0,1 mbar.
> 2. `nu_m` steht auf **8,98 MHz** bei 0,02 mbar — das ist der Wert aus dem
>    Projektdokument, nicht die spaetere Fit-Zahl 9,07 MHz.
> 3. Die Spalte `I183` ist die "Startschaetzung der 183-Grad-Grenze", also
>    der Schmelzpunkt des Weichlots. Das Kriterium ist inzwischen hinfaellig,
>    weil die Spulenenden hartgeloetet werden.

Spalten: `Nr`, `p`, `f0`, `nu_m`, `sigma_p`, `eta_Ersatzmodell`, `I183`.

Besonderheit der Leitfaehigkeit laut Kopf: bei 0,02 mbar ist `sigma_p` aus
dem Drude-Ansatz **mal einer Korrektur auf die kalibrierten Werte**
gerechnet (tabellierte Frequenzen exakt), bei 0,05 und 0,1 mbar dagegen
reines Drude. Die drei Stroeme `I_coil` = a · `I183` mit a = 0,6 / 1,0 / 1,4
waren als Hilfssweep gedacht.

Ergebnisse zu dieser Liste liegen **nicht** vor. Laut Abschnitt 8 des
Uebersichtsdokuments stehen sie im Projektdokument
`rfn-sweep-tmax-spule-plan`, das weiterhin fehlt.
