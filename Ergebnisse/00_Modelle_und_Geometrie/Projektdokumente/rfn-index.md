# RFN-Simulation: Übersicht, gültige Zahlen und Lesereihenfolge

Stand: 11. Oktober 2026. Dieses Dokument ist die Landkarte über alle anderen.
Wenn zwei Dokumente sich widersprechen, gilt das hier.

---

## 1. Die gültigen Zahlen

Alles stammt aus `Spule_test_9.mph`, Stand 8. Oktober 2026: Vakuumradius 300 mm,
Fernfeldelemente 40 mm, Blende im Volumen mit Randschichten, Glaskragen eingebaut.
Betriebspunkt 4 MHz, I₀ = 5 A Scheitelwert, P_wand = 60 W auf die Glasinnenwand,
T_amb = 293,15 K.

### Elektromagnetisch

| Größe | Wert | Gegenprobe | Abweichung |
|---|---|---|---|
| Wechselstromwiderstand R = 2P/I₀² | **130,45 mΩ** | Einzeldraht-Formel 55,34 mΩ | Faktor 2,36 |
| Induktivität L = 4W/I₀² | **1,9515 µH** | Wheeler 2,03 µH | 3,8 % |
| Verluste in der Blende | **152 ± 15 mW** | – | – |
| Skintiefe Kupfer bei 4 MHz | 32,62 µm | – | – |
| Skintiefe Molybdän bei 4 MHz | 58,2 µm | – | – |

Auf ein unendlich großes Gebiet extrapoliert ergeben sich 130,66 mΩ und 1,9547 µH.
Die Differenz zu den gerechneten Werten ist der Restfehler des endlichen
Vakuumgebiets von rund 0,2 Prozent. Welche der beiden Zahlenpaare du in der Arbeit
nennst, ist Geschmackssache, nur konsistent muss es sein. Ich würde die gerechneten
nennen und die Extrapolation als Konvergenznachweis danebenstellen.

Der Faktor 2,36 gegenüber der Einzeldraht-Formel ist der Proximity-Effekt. Darin
stecken etwa zwei Prozent Rückwirkung der Molybdänblende.

### Thermisch

| Körper | Minimum | Maximum |
|---|---|---|
| Spule | 526,6 K / **253,4 °C** | 579,5 K / **306,3 °C** |
| Glas | 435,5 K / 162,4 °C | 704,8 K / **431,6 °C** |
| Blende | 557,5 K / 284,4 °C | 564,4 K / 291,2 °C |
| GFK-Unterlegring | 545,8 K / 272,7 °C | 570,8 K / **297,6 °C** |

### Die Hauptaussage

Der GFK-Unterlegring liegt über seiner Glasübergangstemperatur, und zwar über den
gesamten plausiblen Parameterbereich. Die Sensitivitätsstudie mit elf Varianten gibt
für ihn 191 bis 398 °C, Epoxid-Glasfaser hat ein Tg von 120 bis 140 °C. Selbst im
kältesten Eckfall, also 30 W Wandleistung bei hohen Emissionsgraden, liegt er 50 K
darüber.

Dominierender Parameter ist mit Abstand die Wandleistung: ±70 bis 78 K, gegenüber
±11 bis 20 K für den Emissionsgrad des Molybdäns und weniger für alle anderen.

---

## 2. Was überholt ist

Zwei Dokumente tragen Zahlen vom 30. September, die inzwischen korrigiert sind.
Beide haben oben einen Warnhinweis bekommen.

```
                         September      heute      Grund
R                        125,41 mOhm    130,45     Vakuumgebiet zu klein
L                         1,941 uH       1,9515    Vakuumgebiet zu klein
Spule max                 335,6 °C       306,3     Blende, GFK, Kragen dazu
Glas max                  460,0 °C       431,6     Blende, GFK, Kragen dazu
Blendenverluste          105,6 mW       152        Gebiet und Netz
```

Die Ursache war in allen Fällen dieselbe: Die magnetische Isolierung auf der
Vakuumkugel wirkt wie eine ideal leitende Hülle und drückt bei 80 mm Radius die
Induktivität um 3,3 Prozent nach unten. Die Herleitung und der Konvergenznachweis
stehen in `rfn-netz-und-gebiet.md`.

Nicht überholt sind in diesen beiden Dokumenten die methodischen Abschnitte, also
die Erkenntnis zum Coil-Feature, die COMSOL-Lehren und die Hardware-Konsequenzen.
Die Temperaturschwellen für Weichlot, Viton, PTFE und Kapton gelten unverändert.

---

## 3. Die Dokumente

### `rfn-index.md`
Dieses Dokument. Gültige Zahlen, Landkarte, offene Punkte.

### `rfn-geometrie-cad.md` — aktuell
Die vollständige Auflösung der Inventor-Baugruppe aus den STEP-Dateien. Enthält die
gemeinsame Rotationsachse, die Umrechnung ins COMSOL-Koordinatensystem
(z_COMSOL = s + 36,15 mm) und deren unabhängige Bestätigung über das Glasgefäß, eine
Tabelle mit den Einbaulagen aller sechzehn Bauteile, die Profile von Ring_unten,
GFK_Ring_oben, Flansch und beiden Klammern, und die Auslegung des FFKM-Dichtrings
nach ISO 3601 samt der gefundenen Unstimmigkeit in der Nut.

Für die Arbeit: Kapitel Geometrie und Modellvereinfachung.

### `rfn-netz-und-gebiet.md` — aktuell, der Validierungsteil
Neun Läufe zur Konvergenz des Vakuumgebiets, die 1/R³-Extrapolation mit drei
unabhängig übereinstimmenden Paaren, die Korrektur der bisherigen Zahlen, und die
Validierung der Impedanzrandbedingung an der Blende.

Das ist das Dokument, aus dem der Validierungsabschnitt deiner Arbeit entsteht. Die
Argumentation steht dort in der Reihenfolge, in der man sie aufschreibt.

### `rfn-version7-blende.md` — aktuell, die thermischen Ergebnisse
Aufbau von Version 7 mit Blende und GFK-Unterlegring, der Befund zum leeren Material,
und vor allem die Sensitivitätsstudie mit elf Varianten über Emissionsgrade und
Wandleistung, inklusive Rangfolge und der Bestätigung von T ∝ P^¼ auf 1,2 Prozent.

Für die Arbeit: thermische Ergebnisse und Parameterempfindlichkeit.

### `rfn-version9-aufbau.md` — aktuell, das Baulog
Produktionseinstellung von Version 9, die Reihenfolge der sieben Geometrieschritte mit
Stand, der Glaskragenschritt mit allen Zahlen, und drei methodische Befunde: dass
Knotenextrema zum Vergleichen von Modellständen untauglich sind, dass der freie
Vernetzer global arbeitet, und dass `Lösche Details` nicht angefasst werden darf.

Dieses Dokument wächst mit den verbleibenden Schritten weiter.

### `rfn-spule-stand.md` — teilweise überholt
Der Stand vom 30. September mit Version 6. Zahlen überholt, siehe Abschnitt 2.
Weiterhin gültig und wertvoll: die Erkenntnis, dass das Coil-Feature falsche
Klemmengrößen liefert, der Trick, mf in Studie 2 nicht mitzulösen, und die Liste der
COMSOL-Lehren von Dämpfungsfaktor bis Opazität.

Für die Arbeit: Anhang Numerik, und der Abschnitt Hardware-Konsequenzen.

### `rfn-praesentation-briefing.md` — teilweise überholt
Briefing für den Zwischenstandsbericht an den Betreuer, 30. September. Zahlen
überholt. Die Argumentation zum Proximity-Effekt und die Begründung, warum der Wert
von 1,07 Ω aus Dietz et al. nicht als Vergleich taugt, sind weiterhin richtig und
gehören in die Arbeit.

### `rfn-spule-mph-prompt.md` — historisch
Startprompt vom 19. September für die MPh-Automatisierung. Beschreibt noch das
Platzhaltermodell. Aufgehoben wegen der Lizenz- und Arbeitsregeln, die weiterhin
gelten: nie das Original anfassen, nur eine Session, sauber beenden.

### `rfn-coil-teil1.py`
Das Auswertungsskript aus der ersten Phase, mit der Parameterprüfung gegen Sollwerte.

---

## 4. Skripte und Datendateien

Alle liegen in `Y:\Zwischenspeicher\Konrad\COMSOL-ABEP\`:

```
rfn_vakuumgebiet.py       Sweep A bis E ueber den Vakuumradius
rfn_vakuumgebiet2.py      Sweep F bis I plus 1/R^3-Extrapolation
rfn_sensitivitaet.py      elf Varianten Emissionsgrade und Wandleistung
rfn_gfk_variantentest.py  Variantentest zur Konvergenzsuche Version 7
rfn_parameter_v9.txt      29 Parameter fuer Version 9, "Aus Datei laden"
gefaess_polygon_v4_kragen.txt   Glasprofil mit Kragen, 16 Punkte
```

---

## 5. Modellstände

```
Spule_test_6.mph         Version 6, Spule und Glas, Stand 30.09.
Spule_test_7c.mph        Version 7, plus Blende und GFK-Unterlegring
Spule_test_8.mph         identisch zu 7c, Basis der Sensitivitaetsstudie
Spule_test_9.mph         Produktionsstand, R_air 300, Kragen eingebaut
Spule_test_9b.mph        Blende auf Impedanzrandbedingung, Validierungsbeleg
Spule_test_9_kragen.mph  Sicherungskopie des Kragenstands
```

---

## 6. Offene Punkte

### Blockierend für den weiteren Modellaufbau

Die **thermische Anbindung an die Tankhalterung** ist der größte Hebel und die
größte Unbekannte. Das Modell ist bisher rein strahlungsbegrenzt, deshalb liegt
alles über 300 °C. Sobald Ring_unten thermisch angebunden ist, bricht das ein.
Geplant als Sweep über h_anb von 0 bis 2000 W/(m²·K) plus den Fall fester
Temperatur, dazu der Emissionsgrad des Aluminiums mit 0,1 blank gegen 0,85 eloxiert.

### Geometrieschritte 3 bis 7

GFK_Ring_oben, dann Ring_unten aus Aluminium mit Impedanzrandbedingung, die
FFKM-Dichtung, die beiden Klammern mit dem Flansch, und zum Schluss die thermische
Anbindung. Profile und Lagen stehen alle in `rfn-geometrie-cad.md`.

Vor Schritt 3: vier Mittelwertoperatoren `aveop1` bis `aveop4` anlegen und
`aveop(T)` in die Auswertungstabelle aufnehmen. Knotenextrema sind zum Vergleichen
zweier Modellstände untauglich.

### Im CAD zu klären

Die Lage der Kragenunterseite am Glasgefäß. Meine 34,75 mm stammen aus der
STEP-Rekonstruktion, und die Auflageschulter der unteren Klammer landet damit
1,8 mm daneben. Für Schritt 6 wird der richtige Wert gebraucht.

Die Nut des FFKM-Dichtrings. Sie ist mit 1,00 mm zu flach und radial um 1,3 mm
versetzt. Korrekturvorschlag für einen Ring 56,74 × 1,78: Tiefe 1,35 mm, Breite
2,55 mm, Nut von r 27,70 bis 30,25. Ohne Einfluss auf die Simulation.

### Physikalisch noch offen

Temperaturabhängiger spezifischer Widerstand des Kupfers. Bei 306 °C ist ρ_Cu rund
doppelt so groß, die Skintiefe um √2 größer. Für die Temperatur nebensächlich, für
die Generatoranpassung relevant.

Stromstudie I₀ von 3 bis 7 A.

Thermischer Kontaktwiderstand an den gepressten Fügestellen.
