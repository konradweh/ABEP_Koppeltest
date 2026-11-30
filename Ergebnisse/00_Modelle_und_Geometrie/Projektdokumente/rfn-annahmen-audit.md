# Audit: Annahmen gegen Implementierung, Stand nach dem 41-Punkt-Sweep

Stand 10.11.2026. Anlass ist die Frage, ob der Befund zur Ist-Zustand-Spalte
frühere Ergebnisse umstößt. Kurz: die Schlussfolgerungen stehen, zwei
Zahlenspalten und eine Annahme sind zu korrigieren.

## Was sich als tragfähig erwiesen hat

**Der Kopplungsgrad ist stromunabhängig.** `eta = P_plasma / (P_plasma +
P_metall)`, und alle drei Größen skalieren mit `I²`. Ein falsch gewählter
Spulenstrom kürzt sich heraus. Deshalb bleiben `eta_k(f)`, der daraus
abgeleitete Verlauf von `P_ohm(f)`, die Lage des Optimums und die geschlossene
Form gültig, obwohl die frühere Sweepreihe mit einem inkonsistenten Strom lief.

Bestätigt wurde das direkt: der aus der Feldlösung zurückgerechnete
Kopplungsgrad trifft den vorgegebenen in allen acht Frequenzpunkten auf vier
bis fünf Stellen.

Ebenfalls unberührt, weil Feldgrößen: Induktivität 1,4881 bis 1,3380 µH,
Spulenspannung, Proximity-Faktor 2,28 aus der Netzstudie.

## Was zu korrigieren ist

**Erstens, die Spalten `P_Cu` und `P_Raender` der alten Frequenztabelle.** Sie
wurden bei einem Strom ausgewertet, dessen Herkunft sich nicht mehr
rekonstruieren lässt, und erfüllen die Schließprobe nicht. Ersetzt durch
`rfn_08_sweep41_leistungsbilanz.txt`, wo sie auf 0,03 Prozent schließen.

**Zweitens, die gesamte Ist-Zustand-Spalte.** `eta_k` = 0,7111 bis 0,8918 und
`P_met_ref` = 1,7370 bis 9,3115 stammen aus einem früheren Modellzustand mit
Edelstahl-Unterring. In der jetzigen Datei sind sie nie nachgerechnet worden,
und der Versuch, sie dort anzuwenden, ist an der Schließprobe gescheitert. Sie
sind nicht widerlegt, aber unbestätigt.

**Drittens, der Skineffekt-Exponent.** Angenommen war 0,5, gemessen sind
0,465. Keine Korrektur eines Fehlers, sondern der Ersatz einer Annahme durch
eine Modellgröße. Verschiebt die analytische Optimumsvorhersage von 15,8 auf
rund 16,6 MHz.

## Der eigentliche Denkfehler zwischen Annahme und Implementierung

Die Fallbezeichnungen „Ist-Zustand" und „Weg B" meinten von Anfang an zwei
Dinge gleichzeitig: einen **thermischen** Zustand (`k_tr`, `k_st`, `h_anb`)
und einen **elektrischen** (Werkstoff des Unterrings, und damit `eta_k` und
`P_met_ref`). Im Modell schaltet der Sweep aber nur den thermischen Teil um.
Der elektrische Teil steckt in der Geometrie beziehungsweise in der
Leitfähigkeit an der Impedanz-Randbedingung und wurde nie mitgeschaltet.

Das ist die Lücke. Sie ist nicht in der Physik, sondern zwischen der
Benennung der Fälle und dem, was die Parameterzeilen tatsächlich tun.

Konsequenz für die Zukunft: ein Fall ist erst dann ein Fall, wenn **alle**
seine Parameter in derselben Sweepzeile stehen. Für die Ist-Reihe gehört die
Leitfähigkeit des Unterrings als eigene Zeile dazu, und die Schließprobe
entscheidet in einem Lauf, ob es gegriffen hat.

## Annahmen, die weiter offen sind

**`f_wand` = 0,22.** Reine Worst-Case-Annahme ohne Strahlungsbilanz. Betrifft
vor allem das Glas. Die Kernaussage über die Spule hängt kaum daran, weil die
Spule ihre Wärme aus dem eigenen Verlust bezieht und das Glas kühler ist als
sie, der Nettostrahlungsfluss also von der Spule weg zeigt.

**`h_anb` = 2000 W/(m²K).** Größte Einzelunsicherheit im Thermikmodell,
betrifft die Spule am wenigsten. Zwei Thermoelemente würden es klären.

**`h_scheibe` und die Al2O3-Scheibe.** Der Knoten ist deaktiviert, weil seine
Auswahl auf der ganzen Fuge Blende/Träger wirkt statt nur unter der Scheibe.
Der Kommentar am Parameter sagt das selbst. Ungeklärte Diskrepanz zwischen
gemeinter und implementierter Geometrie.

**`sigma_p` konstant über die Leistungsleiter.** Das ist die
schwerwiegendste offene Annahme. Die Plasmaleitfähigkeit folgt aus `n_e`,
`T_e` und `T_gas` bei einem Betriebspunkt und wird im Sweep von 40 bis 150 W
festgehalten. In Wirklichkeit wächst die Elektronendichte mit der absorbierten
Leistung. Bei kleiner Leistung ist `Re sigma_p` also kleiner als modelliert,
damit `R_plasma` kleiner, damit der nötige Strom größer und die Spule heißer
als gerechnet. **Die Grenzleistungen aus
`rfn_10_grenzleistung_weichlot.txt` sind deshalb eher optimistisch.** Die
Frequenzreihe bei festen 150 W ist davon kaum betroffen, weil dort `sigma_p`
wie vorgesehen mit der Frequenz variiert.

**`sigma_vak` = 0,5 S/m.** Die Eichregularisierung im Vakuum. Offene Frage, ob
sie im EM-Teil Leistung umsetzt, die die Bilanz nicht sieht. Ein
Volumenintegral von `mf.Qrh` über die Vakuumgebiete klärt das in einer
Auswertung ohne Rechenlauf.

## Was der Befund nicht ändert

Die Empfehlung. Das Optimum liegt bei rund 15 MHz, von den verfügbaren
Festfrequenzen ist 13,56 MHz die beste, der Abstand zu 27,12 MHz ist klein und
der zu den heutigen 2 MHz groß. Das folgt aus `eta_k(f)`, und `eta_k` ist die
Größe, die sich als am robustesten erwiesen hat.
