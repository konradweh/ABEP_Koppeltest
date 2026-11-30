# Netz- und Gebietskonvergenz des RFN-Spulenmodells

Stand: 14. Oktober 2026. Abschnitt Version 10 am Ende. Modell `Spule_test_8.mph`, Studie 1, 4 MHz, I0 = 5 A.
Skripte: `rfn_vakuumgebiet.py` und `rfn_vakuumgebiet2.py`.

## Warum das untersucht wurde

Die Aussenflaeche des Vakuumgebiets traegt eine magnetische Isolierung,
also n x A = 0 und damit B.n = 0. Physikalisch ist das eine ideal leitende
Huelle um die Spule. Sie traegt Bildstroeme, verdraengt das Feld nach aussen
und senkt dadurch die Induktivitaet. Die Stoerung skaliert mit (R_maj/R_air)^3,
bei R_air = 80 mm also rund 4,6 Prozent. Das ist dieselbe Groessenordnung wie
der Effekt der Molybdaenblende und damit nicht vernachlaessigbar.

Zweiter Anlass: `Ring_unten` aus Aluminium reicht bis 52,9 mm vom Ursprung,
der Flansch bis 60,3 mm. Bei R_air = 80 mm laege gut leitendes Material
20 bis 27 mm vor einer idealleitenden Randbedingung.

## Alle Laeufe

    Lauf  R_air  h_vak_max   R [mOhm]   L [uH]   P_bl [mW]   Elemente   t [s]
    A       80       6        128.282   1.8894     105.60     572.777    383
    B       80      15        128.053   1.8839     105.73     435.261    327
    C      120      15        gescheitert, relatives Residuum 0.16          319
    D      160      15        130.307   1.9459     130.40     509.815    291
    E      200      15        130.477   1.9501     133.68     593.132    313
    F      200      40        130.319   1.9474     132.21     439.130    307
    G      300      40        130.469   1.9507     132.74     459.657    286
    H      400      40        gescheitert, relatives Residuum 0.035         274
    I      120      15        gescheitert, relatives Residuum 0.15          305

## Netzeffekt des Fernfelds, bei festem Radius gemessen

    6 -> 15 mm bei R_air  80      dR -0.18 %    dL -0.29 %
    15 -> 40 mm bei R_air 200     dR -0.121 %   dL -0.136 %   dP_blende -1.10 %

Die Elementgroesse im Fernfeld wirkt also schwach und gerichtet. Das Nahfeld
bleibt unberuehrt, weil dort Wachstumsrate und Abstand zur Drahtoberflaeche
die Elementgroesse bestimmen und nicht die Obergrenze.

## Gebietskonvergenz, Ansatz y = y_inf - k/R^3

    Paar          R_inf [mOhm]   L_inf [uH]   P_inf [mW]   Netz
     80 / 160       130.629        1.9548       133.92     h 15
    160 / 200       130.655        1.9545       137.12     h 15
    200 / 300       130.532        1.9521       132.96     h 40
    200 / 300       130.690        1.9548       134.42     h 40, netzkorrigiert

    Grenzwerte     R = 130.66 mOhm      Streuung 0.047 %
                   L = 1.9547 uH        Streuung 0.015 %
                   P_blende ca. 135 mW  Streuung 2.4 %

Der Exponent drei war nicht angepasst, er folgt aus dem Bildladungsbild. Drei
unabhaengige Paare ueber einen Radienbereich von 80 bis 300 mm, also einen
Faktor 64 im Stoerterm, liefern denselben Grenzwert. Das bestaetigt das Modell.

Dass P_blende mit 2,4 Prozent streut, waehrend R und L auf Promille
zusammenliegen, zeigt, dass dort nicht mehr das Gebiet limitiert, sondern das
Netz der Blende selbst.

## Korrektur der bisherigen Zahlen

    Groesse        September   Version 8   extrapoliert   Abweichung V8
    R              125.4 mOhm   128.28      130.66          -1.8 %
    L               1.941 uH     1.8894      1.9547         -3.3 %
    P_blende           -        105.60      ca. 135        -21.8 %
    Wheeler-Vergleich   -         4.6 %       3.8 %

Alle bisherigen elektromagnetischen Werte waren systematisch zu klein. Die in
Version 7 angegebene Unsicherheit von plus minus 10 Prozent fuer P_blende wurde
dem Netz zugeschrieben; der tatsaechliche Fehler von rund 22 Prozent kam
ueberwiegend vom Gebiet. Die Blende sitzt im Rueckflusspfad unter der Spule,
und genau den hat die Isolierungskugel bei 80 mm zusammengedrueckt.

Die Temperaturen sind davon nicht betroffen. 29 mW zusaetzliche Blendenverluste
gegen 60 W Wandleistung sind 0,05 Prozent. Die Sensitivitaetsstudie bleibt
gueltig, nur die Zahlen fuer die Generatoranpassung muessen neu.

## Gewaehlte Produktionseinstellung

    R_air       300 mm
    h_vak_max    40 mm

Restfehler gegenueber dem Grenzwert rund 0,07 Prozent aus dem Gebiet und
0,14 Prozent aus dem Fernfeldnetz, zusammen also etwa 0,2 Prozent in L.

Diese Einstellung ist zugleich guenstiger als der bisherige Stand:
459.657 Elemente in 286 s gegen 572.777 Elemente in 383 s bei R_air = 80 und
h_vak_max = 6. Die Vergroeberung im Fernfeld spart mehr, als die Vergroesserung
des Gebiets kostet.

## Konvergenzverhalten des Loesers

Die 40-mm-Laeufe liefen stabiler als die 15-mm-Laeufe. Das passt zur bekannten
Schwaeche der A-Formulierung bei niedrigen Frequenzen: Der regularisierende
Verschiebungsstromterm omega^2 eps_0 betraegt bei 4 MHz rund 5592, die
Curl-Curl-Skala 1/(mu_0 h^2) bei h = 15 mm dagegen 3,5e9 und bei h = 40 mm nur
5,0e8. Groebere Fernfeldelemente verbessern das Verhaeltnis um den Faktor sieben.

Zwei Konfigurationen konvergieren nicht, ohne dass daran etwas falsch waere.
R_air = 120 mm mit h 15 scheiterte zweimal mit Residuen von 0,16 und 0,15, ist
also reproduzierbar und keine Zufaelligkeit. R_air = 400 mm mit h 40 scheiterte
mit 0,035 und damit knapp.

Daraus folgt eine Arbeitsregel fuer alles Weitere, insbesondere fuer die
Alubauteile: Jeden Test mit einem einklammernden Paar planen, nie mit einem
einzelnen Punkt. Ein gescheiterter Lauf ist in diesem Modell normal und kein
Hinweis auf einen Fehler im Aufbau.

## Netzaufbau Version 9

    Netz 1
      Groesse              global vordefiniert "Groeber"
                           max 30.4 mm, min 6.4 mm, Wachstumsrate 1.7,
                           Kruemmungsfaktor 0.8, Aufloesung schmaler Bereiche 0.3
      Spule, Glas, Vakuum aussen, GFK, Blende    Groessenknoten je Gebiet
      Freies Tetraedernetz 1
      Randschichten 1      Gebiet Spule, 5 Lagen, erste 10 um
      Randschichten 2      Gebiet Blende, 4 Lagen, erste 15 um, Dehnung 1.3
                           Raender: nur die beiden ringfoermigen Flachseiten,
                           8 Flaechen, zusammen 3.8703e-3 m^2

Bei R_air = 80 mm ergab das 606.489 Elemente: 453.129 Tetraeder, 151.705
Prismen, 1.655 Pyramiden. Minimale Qualitaet 0,01684, mittlere 0,6814.
Ohne die Blendenrandschichten waren es 572.500, der Aufschlag betraegt also
rund 34.000 Elemente oder 5,9 Prozent.

Zwei Befunde zum Groessenknoten der Blende:

`h_bl_max` ist dort wirkungslos. Mit 1,5 mm und mit 3 mm entstehen 50.191 bzw.
50.227 Randelemente, also derselbe Wert. Die Elementgroesse in der Blende wird
von der Aufloesung schmaler Bereiche bestimmt, weil die Platte mit 0,3 mm
ueberall duenn ist.

Die Aufloesung schmaler Bereiche soll fuer die Blende so niedrig wie moeglich
sein, also auf "Aus der Sequenz" und damit auf dem geerbten Wert 0,3. Ihr Zweck
ist es, mehrere Elemente quer durch ein duennes Gebiet zu legen, und diese
Aufgabe erledigen seit Version 9 die Randschichten gezielt dort, wo der Strom
fliesst. Eine Erhoehung auf 0,4 kostete 51.600 zusaetzliche Tetraeder und
8.200 zusaetzliche Randelemente ohne jeden Gewinn.

## Validierung der Impedanzrandbedingung an der Blende (8.10.2026)

Vor dem Einbau der Aluminiumteile wurde geprueft, ob die Impedanzrandbedingung
die Volumenrechnung ersetzen kann. Die Blende eignet sich dafuer, weil sie
klein genug ist, um sie im Volumen sauber aufzuloesen, und mit 0,3 mm Dicke
bei 58,2 um Skintiefe mit 5,15 Skintiefen am unguenstigen Rand des
Gueltigkeitsbereichs liegt. Der Test ist damit eher streng als nachsichtig.

### Konvergenz der Volumenreferenz

    Blendennetz                         P_blende     Aenderung
    2 Elementlagen, R_air  80           105.60 mW
    2 Elementlagen, R_air 300           132.74 mW     +25.7 %   Gebiet
    4 Randschichten a 15 um, R_air 300  152.48 mW     +14.9 %   Netz
    6 Randschichten a  8 um, R_air 300  151.08 mW      -0.9 %   Rest

Der Lauf mit 6 Lagen meldete ein relatives Residuum von 0,13 und galt COMSOL
als nicht konvergiert. R und L stimmten darin aber auf fuenf Stellen mit dem
konvergierten Lauf ueberein, was zeigt, dass das Feld in Ordnung war. Das ist
ein zweiter unabhaengiger Beleg dafuer, dass in diesem Modell LinErr die
aussagekraeftige Groesse ist und LinRes bei 4 MHz vom Skalenbruch der
A-Formulierung verseucht wird. Zitiert wird 152,48 mW aus dem konvergierten
Lauf, die 151,08 dienen als Netzkonvergenzpruefung.

### Vergleich Volumen gegen Impedanzrandbedingung

    Variante                           R [mOhm]   L [uH]   P_blende [mW]
    Volumen, 4 Lagen a 15 um            130.49    1.9511      152.48
    Impedanz, Oberflaechennetz 0.84 mm  130.48    1.9510      185.24
    Impedanz, Oberflaechennetz 0.50 mm  130.45    1.9516      178.41

    Freiheitsgrade   Volumen 733.147, Impedanz 628.197
    Speicher         Volumen 17.94 GB, Impedanz 14.46 GB

### Ergebnis

Die Rueckwirkung auf die Spule wird exakt reproduziert. R weicht um 0,008
Prozent ab, L um 0,005 Prozent. Abschirmwirkung, Flussverdraengung und die
Aenderung der Stromverteilung im Spulendraht stimmen also.

Die Oberflaechenverluste liegen dagegen 17 bis 22 Prozent zu hoch, und der
Wert haengt vom Oberflaechennetz ab. Der Ueberschuss faellt von 32,76 auf
25,93 mW, waehrend die Elementgroesse von 0,84 auf 0,50 mm faellt, das
entspricht einer Konvergenzordnung von h^0,45. Fuer fuenf Prozent Restfehler
waere ein Oberflaechennetz von rund 0,03 mm noetig.

Die Plattendicke ist nicht die Ursache. Fuer eine Platte endlicher Dicke wird
die effektive Oberflaechenimpedanz zu Z_s coth(gamma d/2) beziehungsweise
Z_s tanh(gamma d/2), mit gamma d = 5,15 (1+j). Beide weichen um exp(-5,15),
also rund ein Prozent, von eins ab.

Die Wurzelordnung weist auf die Kante. Innerhalb von etwa fuenf Skintiefen um
die Aussenkante bei r 25 sind beide Flachseiten nur eine Plattendicke
voneinander entfernt, und dort bricht die Annahme eines halbunendlichen
Leiters zusammen, auf der die Randbedingung beruht. Dieser Streifen umfasst
94 mm^2 oder 2,4 Prozent der Flaeche und muesste fuer die Abweichung die
achtfache mittlere Verlustdichte tragen, was bei Stromverdraengung an einer
scharfen Kante plausibel ist.

### Daraus abgeleitete Arbeitsteilung

Die Blende bleibt im Volumen. Sie kostet mit Randschichten 34.000 Elemente und
liefert dort die belastbare Verlustzahl von 152,5 mW.

Die Aluminiumteile bekommen die Impedanzrandbedingung. Das Volumen waere dort
unbezahlbar, die Wandstaerken liegen mit 33 Skintiefen weit im
Gueltigkeitsbereich, und die Verluste sind thermisch bedeutungslos: Selbst
zwanzig Prozent auf einige hundert Milliwatt verschwinden gegen 60 W
Wandleistung.

Konsequenz fuer die Geometrie: Am Aluring gehoeren die realen Kantenradien von
0,2 bis 0,5 mm ins Modell. Das sind vier bis zehn Skintiefen und erfuellt damit
die Kruemmungsbedingung der Randbedingung. Scharfe Kanten sind hier nicht die
konservative Vereinfachung, sondern die Fehlerquelle.

## Netzaufbau Version 10 (14.10.2026)

Modell `Spule_test_10.mph`. Gegenueber Version 9 drei Geometrieaenderungen:
Option C am oberen GFK-Ring (Bohrung von r 26,5 auf r 30,6, damit die unterste
Spulenwicklung nicht mehr im Ring steckt), die Dichtung als flaechengleiches
Rechteck statt als 32-Punkt-Ellipse, und `Lösche Details` auf 2e-5 m.

### Die elf Gebiete

    Gebiet  Name                 Soll-Volumen
     1      Vakuum_haupt         Rest der Kugel, R_air 300 mm
     2      Abdeckblech            25 164 mm3
     3      Ring_unten             23 968
     4      Vakuum_ringspalt        3 289   abgeschlossen
     5      Ring_oben              16 149   (vor Option C: 19 900)
     6      Glas                   54 339
     7      Dichtring                 310   Rechteck (Ellipse: 305)
     8      Vakuum_nut                121   abgeschlossen
     9      Isolierring               268
    10      Blende                    581
    11      Spule                   7 497

Elf ist die richtige Zahl. Mit der alten Bohrung von 26,5 mm gab es ein
zwoelftes Gebiet von rund 30 mm3, die Durchdringung zwischen der 1x1-Fase am
Glasschulteruebergang und der Ringbohrung. Option C raeumt sie mit weg. Im
Umkehrschluss haette der Ring mit 26,5er Bohrung gar nicht auf der Glasschulter
aufsetzen koennen, er waere 0,6 mm darueber haengengeblieben.

### Toleranz von "Lösche Details"

Zwischen Glasunterseite (z = -26,85) und den beiden Alustegen (z = -27,00)
stehen 0,15 mm Vakuum, innen ueber r 26,0 bis 26,5 und aussen ueber r 28,6 bis
29,5. Das ist das Spiel des Ueberlaststopps und damit der Beleg, dass das Glas
nie auf Aluminium aufsetzt.

Eine zu grobe Detailtoleranz schliesst diesen Spalt und verschweisst Glas und
Aluring zu einer gemeinsamen Flaeche. Im Waermemodell bedeutet das idealen
Kontakt und einen Leitungspfad, den es nicht gibt. Die Toleranz muss deshalb
deutlich unter 0,15 mm liegen; gewaehlt ist 2e-5 m.

Die kuerzesten Kanten der Profile zum Vergleich: Glas 1,03, Ring unten 0,50,
Isolierring 0,30, Blende 0,30, Dichtung als Rechteck 1,15, als Ellipse dagegen
nur 0,112 mm. Die Ellipse war der Ausreisser und der Treiber fuer das Netz, das
Rechteck beseitigt ihn bei gleicher Querschnittsflaeche.

### Netzsequenz

    Netz 1
      Groesse                 global, benutzerdefiniert
                              h_glob_max 114 mm, h_glob_min 0.05 mm,
                              w_glob 1.7, kf_glob 0.8, sr_glob 0.3
      Spule                   h_sp_max 4     h_sp_min 0.9
      Glas                    h_gl_max 2.5   h_gl_min 0.4
      Vakuum aussen           h_vak_max 40   h_vak_min 1    w_vak 1.6
      Dichtring               h_di_max 0.6   h_di_min 0.3
      Blende                  h_bl_max 0.5   h_bl_min 0.1
      GFK-Ring oben           h_ro_max 2.5   h_ro_min 0.4
      Isolierring unten       h_iso_max 1.2  h_iso_min 0.2
      Ring unten              h_al_max 3     h_al_min 1.0
      Vakuumtaschen           h_vt_max 0.8   h_vt_min 0.05   Gebiete 4 und 8
      Abdeckblech             h_blech_max 2.5  h_blech_min 1.0
      Freies Tetraedernetz 1
      Randschichten Spule     n_sp_rs 6, d_sp_rs 8 um,  f_sp_rs 1.25
      Randschichten Blende    n_bl_rs 4, d_bl_rs 15 um, f_bl_rs 1.3

Die beiden Randschichtensaetze sind bewusst verschieden, weil sie verschiedene
Werkstoffe aufloesen. Sechs Lagen ab 8 um mit Faktor 1,25 ergeben 90,1 um und
damit die erste Lage bei einem Viertel der Kupfer-Eindringtiefe von 32,5 um
sowie drei Lagen innerhalb der ersten Eindringtiefe. Vier Lagen ab 15 um mit
Faktor 1,3 ergeben 92,8 um gegen 58,2 um in Molybdaen. Feiner geht bei der
Blende nicht, weil die Platte nur 300 um dick ist und sich die Randschichten
beider Seiten sonst in der Mitte treffen.

### Die Falle: ein Groessenknoten, 21 der 22,6 Millionen Elemente

Der erste lauffaehige Aufbau ergab 22.673.826 Elemente. Die Messung pro Gebiet
ueber Netz 1 -> Statistiken mit Gebietsauswahl brachte es ans Licht:

    Gebiet               vorher      h [mm]        nachher
    Vakuum_ringspalt  15 659 339      0.121         95 475
    Ring_unten         2 697 330      0.420
    Ring_oben          1 390 474      0.459
    Glas               1 309 875      0.702
    Vakuum_nut           545 795      0.123
    Vakuum_haupt         479 262     12.499
    Blende               223 183      0.279
    Spule                160 793      0.717
    Dichtring            138 058      0.265
    Isolierring           38 682      0.387
    Abdeckblech           31 035      1.890

Die Spalte h ist die mittlere Kantenlaenge, zurueckgerechnet aus Elementzahl
und Netzvolumen. In beiden Vakuumtaschen stand sie bei 0,12 mm, und zwar
ueberall. Ein Groessenknoten mit 0,15 mm, der eigentlich nur die zwei 0,15 mm
hohen Spalte betreffen sollte, regierte die kompletten Gebiete. Die
Ringspalttasche ist aber 2 mm breit und 10 mm hoch.

Dazu kam die Ausstrahlung: Ring unten, Ring oben, Glas und Dichtring teilen
sich Flaechen mit den Taschen und erben deren feines Oberflaechennetz. Keiner
der vier erreichte seine eigene Sollgroesse. Zusammen nochmal 5,5 Millionen.

Loesung: Die Taschen bekommen 0,8 mm statt 0,15 mm. In den Spalten selbst geht
der Vernetzer ohnehin auf 0,15 mm herunter, weil nichts Groesseres hineinpasst.
Physikalisch passiert in den Taschen nichts, dort steht Vakuum mit k = 1e-8 und
das Feld ist am kalten Ende vernachlaessigbar. Sie muessen nur existieren,
damit Glas und Aluring getrennte Gebiete bleiben.

### Ergebnis

                        vorher        nachher    Faktor
    Elemente        22 673 826      1 260 147        18
    Randelemente     1 289 461        158 265         8
    Kantenelemente      34 644         14 710

    Minimale Elementqualitaet   0.07302 ohne Randschichten
                                0.0141  mit Randschichten

Die 0,0141 sind kein Mangel. Ein Flaechenelement von 0,9 mm ueber einer ersten
Randschicht von 8 um ergibt ein Aspektverhaeltnis von 112 zu 1, und genau so
sollen Randschichten aussehen. Das COMSOL-Standardmass Schiefe bestraft flache
Prismen. Der aussagekraeftige Wert ist die Qualitaet des Tetraedernetzes, und
die liegt bei 0,073. Das Minimum sitzt im Ringspalt, im Uebergang von 0,8 auf
0,15 mm, und das Histogramm dieses Gebiets ist entsprechend zweigipflig.

### Was nicht funktioniert hat

Der Sweep des Abdeckblechs scheitert mit "Invertiertes Element" in Gebiet 2.
Der Innenmantel ist bei z = -11,55 geteilt, wo die Aussenwand des Alurings
endet, der Aussenmantel ist durchgehend eine Flaeche. Quelle und Ziel passen
damit nicht zueinander. Ersatzweise laeuft das Blech frei vernetzt mit einem
eigenen Groessenknoten und kostet so 31.035 Elemente bei 1,89 mm mittlerer
Kantenlaenge, was voellig ausreicht. Ein axialer Sweep vom unteren zum oberen
Stirnring waere der naechste Versuch, ist aber nicht noetig.

### Arbeitsregeln daraus

Die Elementzahl pro Gebiet messen, nicht schaetzen. Netz 1 -> Statistiken,
Geometrie-Level Gebiet, dann die benannten Auswahlen durchklicken. Elf Klicks
haben hier gefunden, was drei Tage Vermutungen nicht gefunden haben.

Die mittlere Kantenlaenge aus Elementzahl und Netzvolumen zurueckrechnen und
mit der Sollgroesse des zugehoerigen Knotens vergleichen. Wo beide
auseinanderlaufen, regiert etwas anderes.

Feine Groessenknoten wirken nicht nur in ihrem Gebiet. Jede geteilte Flaeche
traegt das Netz ins Nachbargebiet, und von dort waechst es mit w_glob weiter.
