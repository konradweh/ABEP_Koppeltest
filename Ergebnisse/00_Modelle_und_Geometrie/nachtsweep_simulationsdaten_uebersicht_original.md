# RFN Neutralisator, Simulationsdaten aus dem Chat vom 15. bis 28. November 2026

Zweck: Alles, was man braucht, um die Plots mit eigenem Pythonskript neu zu machen. Die Zahlen stehen in den CSV-Dateien, die Formeln und Konstanten hier und in `rfn_17_konstanten.json`.

## 1. Dateien

| Datei | Inhalt |
|---|---|
| `rfn_16_nachtsweep_rohdaten.csv` | 136 Zeilen, eine je gerechnetem Punkt (32 Vorlauf bei 0,04 mbar, 104 Nachtsweep) |
| `rfn_16_nachtsweep_interpoliert_75_150W.csv` | 120 Zeilen, je Druck, Frequenz und Zielleistung (75 und 150 W) |
| `rfn_17_konstanten.json` | Konstanten, Formeln, Korrekturverfahren |
| `rfn_12_sweep_004mbar_kombinationen.txt`, `rfn_14_vorlauf_em_mehrere_druecke.txt`, `rfn_15_sweep_nacht_alles.txt` | Die eingesetzten COMSOL-Listen (nur zur Nachvollziehbarkeit) |

Dezimalpunkt, Komma als Trenner, UTF-8. Temperaturen in K, Leistungen in W, Ströme in A (Amplitude), Frequenz in MHz, Druck in mbar.

## 2. Spalten der Rohdaten

`quelle` (vorlauf_0.04_mbar oder nachtsweep), `p_mbar`, `f_MHz`, `sigma_p_S_m`, `I_A`, `P_pl_W` (Plasma), `P_Cu_W` (Spule), `P_Rand_W` (Impedanzränder, `intop_imp`), `P_Rand_BC_W` (Alternative über `Impedanz_BC`, 3 % höher), `P_ges_W` = P_pl + P_Cu + P_Rand, `eta_gemessen` = P_pl/P_ges, `P_ohm_W` = P_Cu + P_Rand.

Dazu je Bauteil Maximum und Mittel: Blende, Glas, Traeger, Dichtring, Ring_oben, Spule, Abdeckblech, Edelstahlring, Klemmring.

- `T_max_*` und `T_mit_*` sind die Rohwerte aus COMSOL.
- `Tkorr_max_*` und `Tkorr_mit_*` sind auf die echte Plasmaleistung korrigiert. **Für Plots nur diese verwenden.** Beim Vorlauf (0,04 mbar) sind beide Fassungen identisch, weil dort η_k stimmte.
- `Q_thermisch_W` ist die Last, mit der die Thermik tatsächlich lief.

Interpolierte Datei: `p_mbar`, `f_MHz`, `P_ziel_W`, `eta`, `P_ohm_W` = (1−η)·P_ziel, `I_A_skaliert`, `status` (interpoliert, extrapoliert_X.Xprozent oder nicht_erreichbar), `n_Stuetzstellen`, `Pges_min_W`, `Pges_max_W` und die `Tkorr_*`-Spalten. Bei nicht erreichbar sind die Temperaturen leer.

## 3. Raster

- Drücke: 0,01, 0,02, 0,04, 0,07, 0,1 mbar.
- Frequenzen: 4, 6, 8, 10, 12, 13,56, 16, 20, 24, 27,12, 33, 40,68 MHz. Bei 0,04 mbar existieren zusätzlich die vier Leistungsstufen 40, 70, 100 und 150 W für 6, 8, 10, 13,56, 20, 27,12, 33 und 40,68 MHz.
- Nachtsweep stromgesteuert, 104 Zeilen, Ziel 150 und 75 W, Strom auf 14 A begrenzt (9 Zeilen gekappt).

## 4. Konstant in allen Rechnungen (für die Plot-Fußzeile)

- Weg B (Al-Unterring), f_wand = 0,22, k_tr = k_st = 160, h_anb = 2000 W/(m²K), sigma_vak = 0,5 S/m
- I_ref = 5 A, Stromgrenze 14 A (nur Nachtsweep)
- T_Umg = 293,15 K ist meine Annahme bei der Auswertung, nicht aus dem Modell geprüft
- Plasmabasis bei 0,02 mbar: n_e = 3,5e17 m⁻³, T_e = 4,5 eV, T_g = 430 K, Stoßquerschnitt aus dem Projektdokument `rfn-plasmaleitfaehigkeit-herleitung`. n_e, T_e und T_g sind über Leistung und Druck fest. Das ist die größte Modellschwäche.

## 5. Formeln

Plasmaleitfähigkeit (Drude, an die acht 0,04-mbar-Werte angepasst, Abweichung höchstens 0,06 S/m, also Rundung):

    nu     = 453,74 * p            [MHz, p in mbar]
    sigma_p = (3,4604 / p) * nu^2 / (nu^2 + f^2)      [S/m, f in MHz]

Bei 0,01 und 0,1 mbar ist das nur skaliert (σ_DC ∝ 1/p, ν ∝ p) und nicht gemessen. Das Projektdokument rechnet mit ν = 8,98 MHz bei 0,02 mbar, der Fit liefert 9,07 MHz.

Ersatzmodell für den Kopplungsgrad (trifft die gemessenen η bei 0,04 mbar auf 0,4 Prozentpunkte):

    rho = 9,04 * nu * f^(2-0,463) / (f^2 + nu^2),    eta = rho/(1+rho)

Optimum der Frequenz: f_opt ≈ 1,8·ν. Das bestätigen die Daten (8 MHz bei 0,01, 16 bei 0,02, 33 bei 0,04 mbar).

Metallverlust bei I_ref = 5 A bei 0,04 mbar, (Spule + Rand):

    f [MHz]       6       8       10      13,56   20      27,12   33      40,68
    P_met_ref [W] 2,4077  2,7724  3,0887  3,5689  4,2809  4,9464  5,4344  6,0099

Potenzfit: P_met_ref ≈ 1,0295 · f^0,476 (höchstens 0,33 % daneben). Der Druckeinfluss ist nicht vernachlässigbar, die Pläne des Nachtsweeps lagen daher −11,5 bis +5 % neben der Zielleistung.

Stromtreiber im Modell: I = I_ref · sqrt((1−η_k)·P_in / P_met_ref). Mit η_k = 0,88 und P_met_ref = 1,9732 W gilt P_in = 0,65773·I², so wurde der Nachtsweep gefahren.

Leistungsbilanz: alle EM-Leistungen gehen mit I². η ist vom Strom unabhängig. P_ohm = (1−η)·P_ges. Die Schließprobe stimmt auf 0,003 %.

## 6. Thermikkorrektur im Nachtsweep

Die Thermik setzt die Plasmalast als Q = η_k·P_in an, nicht als P_pl aus der EM. Im Nachtsweep war das 0,88·0,65773·I². Beleg: Glasmaximum 523,3 K bei 14 A für vier Drücke, obwohl P_pl zwischen 28 und 114 W lag.

Korrektur: quadratisches Polynom in (Q, P_Cu, P_Rand) plus f, f·Q, f·P_Cu, f² über alle 136 Punkte, Korrektur = F(Q = P_pl) − F(Q = Q_thermisch), auf den Rohwert aufgeschlagen. Kreuzvalidierungsfehler (RMS, K): Glas 1,2, Spule 3,4, Dichtring 0,1, Blende 0,2, Ring oben 0,2, Klemmring 0,2, Abdeckblech 0,2, Träger 0,03, Edelstahlring 0,02. Gegenprobe: die korrigierten Werte bei 0,04 mbar treffen die direkt gerechneten (Spule 520 K bei 27,12 MHz, 615 K bei 6 MHz, Glas 546 K).

Für künftige Läufe muss η_k in der Thermik den echten Wert haben.

## 7. Ergebnisse in Kürze

P_ohm bei 150 W (W), η unabhängig vom Strom:

    p \ f    4      6      8      10     12     13,56  16     20     24     27,12  33     40,68
    0,01    13,97  12,00  11,65  11,85  12,26  12,64  13,28  14,37  15,43  16,22  17,61  19,26
    0,02    17,81  12,46  10,32   9,33   8,87   8,69   8,61   8,76   9,06   9,35   9,94  10,72
    0,04    28,23  17,96  13,26  10,72   9,21   8,43   7,60   6,86   6,51   6,40   6,32   6,42
    0,07    42,12  27,01  19,38  15,01  12,26  10,77   9,12   7,47   6,51   6,03   5,46   5,09
    0,10    53,37  35,24  25,45  19,60  15,81  13,71  11,34   8,91   7,44   6,66   5,70   4,98

Bestes f: 8 (0,01), 16 (0,02), 33 (0,04), ≥ 40,68 (0,07 und 0,1 mbar, Optimum außerhalb des Bereichs).

Temperaturen bei 150 W (korrigiert): Glas 542 bis 546 K und Dichtring höchstens 375 K bei allen Drücken und Frequenzen. Die Spule hat ihr Minimum bei 520 bis 566 K (16 bis 27 MHz, bei 0,01 mbar 10 MHz) und ihr Maximum bei 600 bis 622 K bei niedriger Frequenz. Wärmelast auf Glas und O-Ring hängt praktisch nur an P_in.

T_max,Spule skaliert nicht mit I²: ab etwa 20 MHz hängt sie bei 0,04 mbar fast nur an P_in (386 K bei 40 W, 520 K bei 150 W), darunter kommt der Joule-Anteil dazu (bei 150 W 539 K bei 13,56 MHz, 615 K bei 6 MHz).

## 8. Einschränkungen

- 14 Zielwerte nicht erreichbar (Stromgrenze), vor allem 4 bis 8 MHz bei 0,07 und 0,1 mbar. Bei 4 MHz liefern 14 A bei 0,04, 0,07 und 0,1 mbar nur 82, 55 und 43 W.
- 48 von 120 Zielwerten bis 7,9 % extrapoliert (`status`), Fehler vermutlich unter 3 bis 4 K (Schätzung aus dem Interpolationstest mit 4 bis 6 K bei 80 W Abstand).
- σ_p bei 0,01 und 0,1 mbar ist hochgerechnet.
- n_e fest über Leistung und Druck. In Wirklichkeit steigt n_e mit der Leistung, dann wären die Kurven bei kleiner Leistung zu optimistisch.
- h_anb = 2000 ist die größte Einzelunsicherheit der Thermik, f_wand = 0,22 ein Worst Case.
- Nicht in diesen Dateien: die Frequenzreihe bei 0,02 mbar, die Plots mit 36 Kombinationen und die Spulentests aus den früheren Chatabschnitten. Die stehen in den Projektdokumenten (`rfn-thermik-frequenzreihe-ergebnis`, `rfn-hochdruck-und-neue-plots`, `rfn-sweep-tmax-spule-plan`).

## 9. Konvention für die Plots

Jeder Plot bekommt eine Fußzeile mit den konstanten Größen samt Wert und den Größen, die sich je Punkt ändern (siehe Abschnitt 4).
