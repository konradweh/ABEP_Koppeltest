# RFN COMSOL V12: Unterring statt Träger und Edelstahlring

Stand 03.11.2026. Übergabe an den COMSOL-Chat. Baut auf Modell V11 auf
(`rfn-geometrie-v11-comsol.md`, `rfn_parameter_v11.txt`) und setzt Weg B aus
`rfn-uebergabe-aufbau-v12.md` um, so wie er jetzt konstruiert ist
(`rfn-unterring-v12.md`). Koordinaten wie immer z_COMSOL = z_Konstruktion − 27,35.

## Was sich ändert, in einem Satz

Der GFK-Träger und der Edelstahlring werden ein einziges Aluminiumteil, die
Blende wird durch eine 0,15 mm dünne Glimmerscheibe vom Aluminium isoliert, und
die Schulter liegt mit sechs statt drei Schrauben auf der Frontplatte.

## 1. Parameter laden

`rfn_parameter_v12.txt` über Parameter > Aus Datei laden einlesen. Die Datei
enthält nur neue oder geänderte Werte, zehn Zeilen. Bestehende Namen werden
überschrieben. Alle anderen V11-Parameter bleiben unverändert.

Die drei Parameter der Flachnut (`r_nf_i`, `r_nf_a`, `t_nf`) werden nicht mehr
gebraucht. Erst löschen, wenn kein Geometrieknoten sie mehr benutzt.

## 2. Geometrie

Die Lage aller Flächen bleibt, nur Träger und Stahlring verschmelzen.

1. Die Flachnut an der Unterseite des Edelstahlrings löschen, samt ihrem
   Differenzknoten. Es gibt die Fuge nicht mehr, an der sie lag.
2. Taschenwand des Trägers auf `r_tr_tasche` = 36,3 (vorher 36,5).
3. Träger und Edelstahlring mit einer **Vereinigung** zu einem Objekt
   zusammenfassen. *Innere Ränder behalten* ausschalten, damit die Fläche bei
   z −22,85 zwischen beiden verschwindet. Ergebnisobjekt als Auswahl
   `Unterring` anlegen.
4. Kein Glimmer als Gebiet. Die Scheibe ist nur 0,15 dick und wird als Dünne
   Schicht auf den Kontaktrand gelegt (Abschnitt 4). Der Taschenboden bleibt
   bei `z_tr_decke` = −26,85 auf der Blendenoberseite.
5. Freistich, Bohrungen, PEEK-Schrauben und Keramikhülse bleiben wie bisher
   draußen. Der Kontaktbolzen ist thermisch nachweislich wirkungslos.

Profil des Unterrings im Modell, rotiert um z:

| Abschnitt | r | z |
|---|---|---|
| unten, in der Frontplatte | 31,3 bis 40 | −28,85 bis −22,85 |
| Tasche (ausgespart) | 31,3 bis 36,3 | −28,85 bis −26,85 |
| Schulter | 31,3 bis 44 | −22,85 bis −17,35 |
| Radialnut (ausgespart) | 31,3 bis 33,05 | −21,65 bis −18,05 |

Kontrolle: Volumenintegral über `Unterring` = **24 820 mm³**. Das reale Teil
hat 23 645 mm³, der Unterschied sind Bohrungen und Freistich. Real ist die
Bohrung unten 31,1 und die Tasche 0,15 tiefer, beides im Modell vereinfacht
wie schon in V11.

## 3. Material

Neues Material **Al 6082** für `Unterring`, nicht das Reinaluminium aus der
Bibliothek:

| Größe | Wert |
|---|---|
| k | `k_ur` 170 W/(m·K) |
| ρ | 2700 kg/m³ |
| cp | 900 J/(kg·K) |
| σ | `sigma_ur` 2,5e7 S/m |
| ε | `eps_ur` 0,07, blank gedreht |

Für die Dünne Schicht reichen `k_mi` und `t_mi` direkt im Knoten.

## 4. Wärmeübertragung

**Kontakte**

| Kontakt | V11 | V12 |
|---|---|---|
| Blende oben – Taschenboden | r 31,3 bis 36, direkt | r `r_mi_i` 31,4 bis 36, **Dünne Schicht** Glimmer plus Kontakt `h_mi` |
| Träger – Edelstahlring | Fuge 1658 mm² | **entfällt**, ein Gebiet |
| Stahlring – Frontplatte (h_anb) | r 40 bis 44 | Unterring-Schulter r 40 bis 44, `h_anb` 2000 |
| Träger-Außenwand r 40 – Frontplatte | im Entwurf V12 schon entfernt | bleibt entfernt, Passung mit Spiel |
| Blende unten – Klemmring | r 23 bis 36 | unverändert |

So legst du die Glimmerschicht an:
1. Rand auswählen: Kontaktfläche Blende oben gegen Taschenboden. Mit einer
   **Zylinder-Auswahl** von r 31,4 bis 36 bei z −26,85 arbeiten, nicht
   anklicken. Die Fläche besteht aus vier Vierteln, das war in V11 schon
   einmal der Fehler bei `h_anb`.
2. Knoten *Dünne Schicht*, Schichttyp *Thermisch resistiv*, Dicke `t_mi`,
   Wärmeleitfähigkeit `k_mi`.
3. Die beiden trockenen Grenzflächen am Glimmer als zusätzlichen
   Kontaktwiderstand: entweder ein zweiter Knoten *Thermischer Kontakt* mit
   `h_mi`, oder die Schichtdicke effektiv erhöhen auf
   t_eff = t_mi + k_mi·(2/h_mi). Bei h_mi 500 sind das 0,15 + 2,0 = 2,15 mm.
   Der Kontakt ist also wichtiger als der Glimmer selbst.
4. Der Ring r 31,3 bis 31,4 hat im realen Teil keinen Glimmer und keinen Kontakt. Im Modell bleibt er Spalt.

Die **Emissionsfläche** des Unterrings mit `eps_ur` belegen. Der Knoten mit
`eps_st` für den Edelstahlring entfällt. Der Klemmring behält `eps_st`.

Strahlungsflächen neu prüfen: Die Fläche bei z −22,85 innen zwischen Träger und
Stahlring gibt es nicht mehr. Alles andere bleibt.

## 5. Feldproblem

- In `mf_passiv` den Unterring statt Träger und Edelstahlring aufnehmen. Der
  Träger war GFK und damit nicht leitend, jetzt ist der ganze Unterring Leiter.
- `Impedanz_BC` auf alle Ränder des Unterrings mit `sigma_ur`.
- Erwartung: Der Verlust im Ring fällt gegenüber Stahl etwa mit
  √(σ_St/σ_Al), also auf rund ein Viertel. L sinkt etwas, weil Aluminium mehr
  Fluss verdrängt. Beides ist Ergebnis, kein Fehler.
- Danach Studie 1 neu rechnen, bevor die Wärmestudie die Verluste übernimmt.

## 6. Was gerechnet werden soll

1. **Basislauf** P_wand 60 W, `h_anb` 2000, `h_mi` 500, Gitter oder Lochblech wie
   im letzten V12-Entwurf. Zu vergleichen mit der Tabelle in
   `rfn-uebergabe-aufbau-v12.md`, Weg B: Träger 41 °C, Dichtring 102 °C, Ring
   oben 159 °C, Glas 294 °C. Die Übergabe hatte den Glimmer ohne Kontaktwiderstand.
   Mit `h_mi` 500 wird die Blende wärmer.
2. **Sweep `h_mi`** 300, 500, 1000, 2000. Wie viel bringt Indium- oder
   Weichkupferfolie unter der Blende?
3. **Sweep `h_anb`** 500, 1000, 2000, 3000. Wie viel bringen die sechs Schrauben?
4. **Leistung** 60, 120, 150 W bei Bestwerten. Ab welcher Leistung erreicht der
   GFK-Ring oben 140 °C? Ab welcher die PEEK-Klemmschrauben an der Blende
   200 °C? Deren Temperatur ist die Blendentemperatur am Rand r 33,5.

## 7. Auswertung, neue Messpunkte

- Blende am Rand r 33,5, z −27,1: Temperatur der PEEK-Schrauben.
- Unterring Schulter oben r 38, z −17,35: zum Vergleich mit einem Thermoelement im Versuch.
- Temperatursprung über die Glimmerschicht, mittlerer Wert über den Rand.

## 8. Was gleich bleibt

GFK-Ring oben (Geometrie V9 mit Lippe), Glas, Spule, Spulenstäbe, O-Ring
radial, Klemmring, Blende, Abdeckblech, Deckel. Die drei zusätzlichen Randnuten im GFK-Ring
sind thermisch bedeutungslos und kommen nicht ins Modell.

## 9. Punktlisten für die Polygon-Knoten

Je Körper eine Datei `polygon_<name>_v12.txt`, zwei Spalten r und z in mm, z in
COMSOL-Koordinaten. Im Arbeitsebenen-Polygon unter *Koordinaten > Aus Datei laden*
einlesen, Typ *Geschlossene Kurve*, dann um die z-Achse rotieren. Alle Volumina
sind nachgerechnet.

| Datei | Punkte | Volumen mm³ | Status |
|---|---|---|---|
| polygon_unterring_v12.txt | 12 | 24 819 | **neu**, ersetzt Träger und Edelstahlring |
| polygon_blende_v12.txt | 4 | 2 022 | wie V11 |
| polygon_klemmring_v12.txt | 4 | 3 614 | wie V11 |
| polygon_oring_radial_v12.txt | 4 | 1 110 | wie V11 |
| polygon_gfk_ring_oben_v12.txt | 9 | 18 604 | wie V11/V9, mit Lippe und Fase |

Unterring mit Parametern, falls du die Punkte lieber als Ausdrücke einträgst:

    1  r_tr_i        z_tr_decke    31.3   -26.85
    2  r_tr_tasche   z_tr_decke    36.3   -26.85
    3  r_tr_tasche   z_tr_u        36.3   -28.85
    4  r_tr_a        z_tr_u        40     -28.85
    5  r_tr_a        z_st_u        40     -22.85
    6  r_st_a        z_st_u        44     -22.85
    7  r_st_a        z_st_o        44     -17.35
    8  r_st_i        z_st_o        31.3   -17.35
    9  r_st_i        z_nr_o        31.3   -18.05
    10 r_nr_a        z_nr_o        33.05  -18.05
    11 r_nr_a        z_nr_u        33.05  -21.65
    12 r_st_i        z_nr_u        31.3   -21.65

Punkt 1 bis 3 ist die Tasche, Punkt 4 bis 6 die Stufe zur Schulter bei z −22,85,
Punkt 8 bis 12 die Radialnut. Von Punkt 12 zurück zu Punkt 1 läuft die Bohrung
r 31,3 durch, ohne Fuge. Mit diesem einen Polygon brauchst du die Vereinigung aus
Abschnitt 2 nicht. Die Polygone von Träger und Edelstahlring einfach löschen
und dieses an ihre Stelle setzen. Die benannten Auswahlen danach neu zuweisen.

## 10. Variante: Glimmer als eigenes Gebiet

Statt der Dünnen Schicht aus Abschnitt 4 geht auch die echte Geometrie. Dann
zwei andere Dateien nehmen:

| Datei | Punkte | Volumen mm³ |
|---|---|---|
| polygon_glimmer_geo_v12.txt | 4 | 146 |
| polygon_unterring_mit_glimmer_v12.txt | 12 | 24 660 |

Glimmer: r 31,4 bis 36, z −26,85 bis −26,70, also `r_mi_i` bis `r_bl_a`, von
der Blendenoberseite `z_tr_decke` bis `z_tr_decke + t_mi`. Der Unterring hat
dann seinen Taschenboden bei −26,70 statt −26,85 (Punkte 1 und 2), so wie das
reale Teil. Zwischen r 31,3 und 31,4 bleibt ein 0,15 hoher Spalt, er gehört zu
Vakuum_ringspalt.

Material Glimmer: k `k_mi` 0,5, ρ 2800, cp 880, εr 6, σ 0. Im Feldteil
aktiv als Dielektrikum, thermisch die beiden Ränder oben und unten mit
Thermischer Kontakt `h_mi`.

Netz: 0,15 mm dick. Mindestens zwei Elemente über die Dicke, am besten ein
Swept-Netz oder eine Randschicht, sonst zieht der Glimmer das ganze Netz
herunter. Wenn das Netz zu groß wird, zurück zur Dünnen Schicht. Thermisch sind
beide Wege gleichwertig, weil der Glimmer nur senkrecht leitet.
