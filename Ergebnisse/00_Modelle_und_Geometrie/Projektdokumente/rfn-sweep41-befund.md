# 41-Punkt-Sweep: Validierung und Befund zur Ist-Zustand-Spalte

Stand 10.11.2026. Lauf vom 06.11. abends, Studie 3 in
`Spule_test_15_thermik.mph`. Auswertung der Leistungsintegrale.

## Das Modell validiert sich selbst

Zwei voneinander unabhängige Proben, über alle 33 gültigen Zeilen:

```
Schliessprobe   P_Cu + P_Raender  gegen  P_ohm = (1 - eta_k) * P_in
                groesster Fehler  0.034 %

Bilanzprobe     P_plasma + P_Cu + P_Raender  gegen  P_in
                groesster Fehler  0.058 %
```

Die Bilanzprobe ist die stärkere der beiden, weil sie nichts voraussetzt: die
Summe aller Verluste muss die eingespeiste Leistung ergeben. Sie tut es auf
sechs Hundertstel Prozent.

Daraus folgt der zurückgerechnete Kopplungsgrad
`eta = P_plasma / (P_plasma + P_Cu + P_Raender)`:

```
f [MHz]      2        3        4        6       10     13.56    27.12    40.68
vorgegeben   0.75450  0.83930  0.88000  0.91630 0.93730 0.94210  0.93910  0.92640
gemessen     0.75451  0.83929  0.87999  0.91626 0.93729 0.94212  0.93905  0.92641
```

Vier bis fünf Stellen Übereinstimmung. Die Leistungskette ist damit nicht nur
plausibel, sondern aus der Feldlösung heraus bestätigt.

## Die Ist-Zustand-Spalte gehört nicht in diese Datei

Dieselben Proben an den acht Ist-Zustand-Zeilen:

```
f [MHz]   P_ohm soll   P_met ist   Abw.      P_summe   Abw.    P_met_ref impliziert
  2.00        43.335      34.486   -20.4 %   140.49    -6.3 %      1.3823
  3.00        29.235      23.004   -21.3 %   143.14    -4.6 %      1.7044
  4.00        22.245      17.334   -22.1 %   144.44    -3.7 %      1.9735
  6.00        15.945      12.194   -23.5 %   145.60    -2.9 %      2.4129
 10.00        12.405       9.172   -26.1 %   146.27    -2.5 %      3.1019
 13.56        11.745       8.464   -27.9 %   146.23    -2.5 %      3.5950
 27.12        13.110       8.861   -32.4 %   145.38    -3.1 %      5.0063
 40.68        16.230      10.601   -34.7 %   144.05    -4.0 %      6.0819
```

Die letzte Spalte ist der Beweis. Das zurückgerechnete `P_met_ref` trifft in
jeder Zeile den Wert der **Aluminium**-Reihe, nicht den eingetragenen
Ist-Zustand-Wert. Auch der gemessene Kopplungsgrad ist in diesen acht Zeilen
identisch mit dem der Aluminium-Reihe.

Das Modell war also elektrisch die ganze Zeit in der Aluminium-Konfiguration.
Die Ist-Zustand-Zeilen sind dieselbe Elektrik, nur mit einem aus fremden
Referenzwerten abgeleiteten und dadurch zu kleinen Spulenstrom gefahren. Die
geänderten `k_tr`, `k_st` und `h_anb` wirken korrekt, aber die Last stimmt
nicht, und damit sind die Temperaturen dieser acht Zeilen unbrauchbar.

Für die Ist-Reihe muss das Modell elektrisch auf Edelstahl umgestellt werden,
vermutlich über die Leitfähigkeit an der Impedanz-Randbedingung des
Unterrings. Die Schliessprobe entscheidet danach in einem einzigen Lauf, ob
die Umstellung gegriffen hat.

## Neuer Befund: der Skineffekt-Exponent ist gemessen, nicht angenommen

Aus `R_Cu = 2 * P_Cu / I_spule^2` über die acht Frequenzpunkte:

```
f [MHz]    2       3       4       6      10     13.56   27.12   40.68
R [Ohm]  0.0889  0.1095  0.1266  0.1540  0.1956  0.2244  0.3037  0.3631

Anpassung:  R ~ f^0.465      (ideal waere 0.5)
```

Der Exponent liegt unter dem Lehrbuchwert, weil die Spule bei niedrigen
Frequenzen noch nicht vollständig im Skinregime ist. Für die geschlossene Form
des Optimums bedeutet das

```
omega_opt = nu_m * sqrt((2 - alpha) / alpha)
  alpha = 0.5    ->  1.732 * nu_m
  alpha = 0.465  ->  1.817 * nu_m        also 4.9 % hoeher
```

Das verschiebt die analytische Vorhersage von 15,8 auf rund 16,6 MHz und
vergrößert den Abstand zur numerischen 15,1 MHz leicht. Beide Zahlen bleiben
innerhalb der Unsicherheit von `nu_m`, aber der Exponent ist jetzt eine
gemessene Größe des Modells statt einer Annahme, und das gehört so in die
Arbeit.

## Weitere bestätigte Größen

Induktivität aus der gemittelten magnetischen Energie: 1,4881 µH bei 2 MHz,
fallend auf 1,3380 µH bei 40,68 MHz. Deckt sich auf vier Stellen mit der
früheren Auswertung.

Flächen der Auswahlen: `Imp_sauber` 0,062410 m², `Impedanz_BC` 0,062907 m²,
`Stahl_raender` 0,0078722 m², `Alu_raender` 0,054674 m², Spulenvolumen
7,1001e-6 m³. Alle über den ganzen Sweep konstant, die Auswahlen sind also
stabil.

## Offen

Die Temperaturspalten des Laufs sind noch nicht ausgewertet. Erst damit
entstehen die beiden Abbildungen Temperatur über Frequenz und Temperatur über
Spulenstrom.

Daten: `rfn_08_sweep41_leistungsbilanz.txt` enthält die 33 gültigen Zeilen mit
beiden Proben als eigene Spalten.
