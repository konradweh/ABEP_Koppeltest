# Die Projektdokumente aus dem Claude-Projekt „ABEP"

Sieben Dokumente aus der Wissensablage des Claude-Projekts **ABEP** (dort
unter `claude/`), am 28.11.2026 bereitgestellt. Die Volltexte liegen in
`Projektdokumente/`.

Dasselbe `claude/`-Präfix taucht schon in `geometrie_v11_beschreibung.md`
auf („Parameterdatei zum Laden: `claude/rfn_parameter_v11.txt`"). Es meint
durchgängig die Projektablage, kein lokales Verzeichnis. Die Dokumente
tragen keine Angabe, aus welchem Chat sie stammen; bekannt sind nur Inhalt
und Zeitstempel. Die Rohdaten dahinter sind aus COMSOL eingefügte Tabellen.

Laut Konrad Wehkamp liegen in der Projektablage **über 70 Dokumente**. Die
sieben hier sind die, auf die das Übersichtsdokument des Nachtsweeps und
der Index verweisen.

---

## Lesereihenfolge

| # | Dokument | Stand | Wofür |
|---|---|---|---|
| 1 | `rfn-index.md` | 11.10. | Landkarte der **frühen** Modellstände, heute überholt |
| 2 | `rfn-sweep41-befund.md` | 10.11. | Validierung des Modells, Befund zur Ist-Zustand-Spalte |
| 3 | `rfn-thermik-frequenzreihe-ergebnis.md` | 10.11. | die thermischen Ergebnisse bei 0,02 mbar |
| 4 | `rfn-annahmen-audit.md` | 10.11. | was die Annahmen aushalten, was nicht |
| 5 | `rfn-plasmaleitfaehigkeit-herleitung.md` | 12.11. | woher `sigma_p` kommt und was daran wackelt |
| 6 | `rfn-netz-und-gebiet.md` | 14.10. | **der Validierungsnachweis**: Gebiets- und Netzkonvergenz |
| 7 | `rfn-comsol-v12-unterring.md` | 03.11. | Spezifikation von **V12**, dem aktuellen Hardwarestand |

Für die Ausarbeitung sind 2 bis 6 die tragenden — 6 liefert den
Validierungsabschnitt, 2 bis 5 die Ergebnisse und ihre Grenzen. `rfn-index`
ist Zeitdokument, 7 ist der Plan für den nächsten Rechenlauf.

---

## 1. `rfn-index.md` — 11.10.2026

Die Landkarte über die frühen Modellstände, aus `Spule_test_9.mph` (Stand
08.10.). Betriebspunkt 4 MHz, `I₀` = 5 A Scheitelwert, **`P_wand` = 60 W**,
`T_amb` = 293,15 K.

> Das Dokument sagt von sich: „Wenn zwei Dokumente sich widersprechen, gilt
> das hier." Das galt am 11.10. **Heute ist es inhaltlich überholt** — die
> Zahlen gehören zur alten Aufnahme, vor Geometrie v11 und vor Weg B.

### Elektromagnetisch

| Größe | Wert | Gegenprobe |
|---|---|---|
| `R` = 2P/I₀² | 130,45 mΩ | Einzeldraht 55,34 mΩ → Faktor **2,36** Proximity |
| `L` = 4W/I₀² | 1,9515 µH | Wheeler 2,03 µH, 3,8 % |
| Verluste in der Blende | 152 ± 15 mW | — |
| Skintiefe Cu bei 4 MHz | 32,62 µm | — |
| Skintiefe Mo bei 4 MHz | 58,2 µm | — |

Auf unendliches Gebiet extrapoliert: 130,66 mΩ und 1,9547 µH, Restfehler
des endlichen Vakuumgebiets also rund 0,2 %.

**Verglichen mit v11:** `L` = 1,95 µH gegen 1,4881…1,3380 µH, Proximity
2,36 gegen 2,28. Der Unterschied ist erheblich — diese Zahlen dürfen nicht
mit den heutigen vermischt werden.

### Thermisch

| Körper | Minimum | Maximum |
|---|---|---|
| Spule | 253,4 °C | 306,3 °C |
| Glas | 162,4 °C | 431,6 °C |
| Blende | 284,4 °C | 291,2 °C |
| GFK-Unterlegring | 272,7 °C | **297,6 °C** |

**Die Hauptaussage von damals:** Der GFK-Unterlegring liegt über seiner
Glasübergangstemperatur, und zwar über den ganzen plausiblen
Parameterbereich. Die Sensitivitätsstudie mit elf Varianten gibt 191 bis
398 °C, Epoxid-Glasfaser hat ein Tg von 120 bis 140 °C. Selbst im kältesten
Eckfall liegt er 50 K darüber.

Das ist der Grund, warum die untere Aufnahme überhaupt neu konstruiert
wurde. Dominierender Parameter ist mit Abstand die Wandleistung, ±70 bis
78 K.

### Zwei Dinge, die sonst nirgends stehen

**Der Ablageort.** Skripte und Datendateien liegen laut Index in

    Y:\Zwischenspeicher\Konrad\COMSOL-ABEP\

Dort auch `rfn_vakuumgebiet.py`, `rfn_vakuumgebiet2.py`,
`rfn_sensitivitaet.py`, `rfn_gfk_variantentest.py`, `rfn_parameter_v9.txt`
und `gefaess_polygon_v4_kragen.txt`. Das Laufwerk war beim Anlegen dieser
Sammlung nicht gemountet. Siehe Befund B2.

**Die Modellstände.** `Spule_test_6` (V6, Spule und Glas, 30.09.),
`7c` (V7, plus Blende und GFK-Unterlegring), `8` (identisch zu 7c, Basis
der Sensitivitätsstudie), `9` (Produktionsstand, R_air 300, Kragen),
`9b` (Blende auf Impedanzrandbedingung, Validierungsbeleg),
`9_kragen` (Sicherung). Mit `10` und `15_thermik` sind das mindestens
**acht** Modellstände.

### Weitere Dokumente, die der Index nennt

`rfn-geometrie-cad.md`, `rfn-netz-und-gebiet.md`, `rfn-version7-blende.md`,
`rfn-version9-aufbau.md`, `rfn-spule-stand.md`,
`rfn-praesentation-briefing.md`, `rfn-spule-mph-prompt.md`,
`rfn-coil-teil1.py`. Keines davon liegt hier.

`rfn-netz-und-gebiet.md` liegt inzwischen vor, siehe Abschnitt 6. Die
übrigen sieben fehlen weiterhin.

---

## 2. `rfn-sweep41-befund.md` — 10.11.2026

Auswertung des 41-Punkt-Sweeps vom 06.11., Studie 3 in
`Spule_test_15_thermik.mph`.

### Das Modell validiert sich selbst

| Probe | größter Fehler |
|---|---|
| Schließprobe `P_Cu` + `P_Raender` gegen `P_ohm` | 0,034 % |
| Bilanzprobe `P_plasma` + `P_Cu` + `P_Raender` gegen `P_in` | 0,058 % |

Die Bilanzprobe ist die stärkere, weil sie nichts voraussetzt. Der
zurückgerechnete Kopplungsgrad trifft den vorgegebenen auf vier bis fünf
Stellen.

### Der Befund zur Ist-Zustand-Spalte

**Das Modell war elektrisch die ganze Zeit in der
Aluminium-Konfiguration.** Das zurückgerechnete `P_met_ref` trifft in jeder
der acht Ist-Zeilen den Aluminium-Wert, nicht den eingetragenen. Die
Abweichungen laufen von −20,4 % bei 2 MHz auf −34,7 % bei 40,68 MHz.

Die acht Zeilen sind dieselbe Elektrik, nur mit zu kleinem Spulenstrom
gefahren. `k_tr`, `k_st` und `h_anb` wirkten korrekt, die Last nicht.
Siehe Befund A4.

### Der gemessene Skineffekt-Exponent

| f [MHz] | 2 | 3 | 4 | 6 | 10 | 13,56 | 27,12 | 40,68 |
|---|---|---|---|---|---|---|---|---|
| `R_Cu` [Ω] | 0,0889 | 0,1095 | 0,1266 | 0,1540 | 0,1956 | 0,2244 | 0,3037 | 0,3631 |

Anpassung `R ~ f^0,465`. **Gegen die lokale Tabelle
`leistungsbilanz_sweep_33_punkte.txt` auf allen acht Frequenzen geprüft,
Abweichung unter 4e-5 Ω.**

Der Exponent liegt unter 0,5, weil die Spule bei niedrigen Frequenzen noch
nicht vollständig im Skinregime ist. Folge für das Optimum: 1,817·`nu_m`
statt 1,732·`nu_m`, also 16,6 statt 15,8 MHz. Siehe Befund A8.

### Weitere bestätigte Größen

Induktivität 1,4881 µH bei 2 MHz, fallend auf 1,3380 µH bei 40,68 MHz.
Flächen der Auswahlen: `Imp_sauber` 0,062410 m², `Impedanz_BC` 0,062907 m²,
`Stahl_raender` 0,0078722 m², `Alu_raender` 0,054674 m², Spulenvolumen
7,1001e-6 m³ — alle über den ganzen Sweep konstant, die Auswahlen sind also
stabil.

---

## 3. `rfn-thermik-frequenzreihe-ergebnis.md` — 10.11.2026

Die 33 gültigen Zeilen, Weg B, 0,02 mbar.

> **Dieses Dokument ist die Quelle der Tabellen
> `bauteiltemperaturen_sweep_33_punkte.txt` und
> `grenzleistung_weichlot_183C.txt`.** Beide genannten Zahlen ließen sich
> lokal exakt wiederfinden.

### Maximaltemperaturen bei 150 W [°C]

| f [MHz] | 2 | 3 | 4 | 6 | 10 | 13,56 | 27,12 | 40,68 |
|---|---|---|---|---|---|---|---|---|
| Spule | 445,3 | 381,1 | 342,3 | 299,6 | 271,8 | **267,2** | 278,3 | 303,2 |
| Glas | 294,1 | 276,7 | 272,1 | 268,9 | 266,9 | 266,3 | 265,9 | 266,3 |
| Ring oben | 192,0 | 161,1 | 145,3 | 130,6 | 121,9 | 120,0 | 121,6 | 127,7 |
| Dichtring | 112,3 | 101,6 | 96,3 | 91,5 | 88,7 | 88,1 | 88,6 | 90,6 |

**Das Spulenminimum liegt bei 13,56 MHz.** Von 2 MHz dorthin fällt die
Temperatur um 178 K. Es liegt genau dort, wo auch der ohmsche Restverlust
minimal wird, und das ist kein Zufall: die Spule hat praktisch keinen
Wärmepfad, ihre Temperatur folgt direkt ihrer eigenen Verlustleistung.

Das Glas ist dagegen fast unempfindlich, 294 auf 266 °C über eine Dekade.
Es sieht im Wesentlichen `P_wand`, und steigender Kopplungsgrad und feste
Eingangsleistung heben sich fast auf.

### Der eigentlich interessante Befund

| f [MHz] | zulässige Spulenleistung | Strom (Amplitude) |
|---|---|---|
| 3 | unter 40 W | unter 9,7 A |
| 4 | 45,5 W | 8,28 A |
| 13,56 | 76,9 W | 5,54 A |
| 27,12 | 71,1 W | 4,63 A |
| 40,68 | 60,4 W | 4,27 A |

**Der Wechsel von 4 auf 13,56 MHz verdoppelt die nutzbare Leistung fast.**
Und unübersehbar: der Auslegungsfall von 150 W war mit der damaligen
Lötstelle bei **keiner** Frequenz erreichbar. Entweder bekommt die Spule
einen Wärmepfad, oder die Verbindung wird anders ausgeführt — hartgelötet,
gecrimpt oder geschweißt.

Das ist eine **Forderung, keine Lösung**: die Gesamtzusammenfassung vom
28.11.2026 führt sie weiterhin als offenen Hardwarepunkt. Siehe Befund C3.

### Wiederholprobe

Die fünf Punkte bei 150 W tauchen im Sweep doppelt auf, einmal im
Frequenzblock und einmal am oberen Ende der Leistungsleiter. Die Werte sind
auf alle ausgegebenen Stellen identisch — der Sweep ist reproduzierbar und
die Zeilen sind nicht vertauscht. Das erklärt die doppelten Zeilen in
`bauteiltemperaturen_sweep_33_punkte.txt`.

---

## 4. `rfn-annahmen-audit.md` — 10.11.2026

Prüft, welche Annahmen den Befund aus dem 41-Punkt-Sweep überstehen.

### Tragfähig

**Der Kopplungsgrad ist stromunabhängig.** `eta` = `P_plasma`/(`P_plasma` +
`P_metall`), und alle drei Größen skalieren mit `I²` — ein falsch gewählter
Strom kürzt sich heraus. Deshalb bleiben `eta_k(f)`, der Verlauf von
`P_ohm(f)`, die Lage des Optimums und die geschlossene Form gültig, obwohl
die frühere Sweepreihe mit inkonsistentem Strom lief.

Ebenfalls unberührt, weil Feldgrößen: Induktivität, Spulenspannung,
Proximity-Faktor 2,28.

### Der eigentliche Denkfehler

> Die Fallbezeichnungen „Ist-Zustand" und „Weg B" meinten von Anfang an
> zwei Dinge gleichzeitig: einen **thermischen** Zustand und einen
> **elektrischen**. Im Modell schaltet der Sweep aber nur den thermischen
> Teil um.

Daraus die Arbeitsregel, die über diesen Fall hinaus gilt:

> **Ein Fall ist erst dann ein Fall, wenn alle seine Parameter in derselben
> Sweepzeile stehen.**

### Offene Annahmen

| Annahme | Bewertung |
|---|---|
| `f_wand` = 0,22 | Worst Case ohne Strahlungsbilanz; betrifft vor allem das Glas, die Spule kaum |
| `h_anb` = 2000 W/(m²K) | größte Einzelunsicherheit, betrifft die Spule am wenigsten; zwei Thermoelemente würden es klären |
| `h_scheibe` / Al2O3-Scheibe | **Knoten deaktiviert**, Auswahl wirkt auf die ganze Fuge Blende/Träger statt nur unter der Scheibe. Siehe Befund A7 |
| `sigma_p` konstant über die Leistung | **schwerwiegendste offene Annahme**, macht die Grenzleistungen optimistisch. Siehe Befund A6 |
| `sigma_vak` = 0,5 S/m | offen, ob sie im EM-Teil Leistung umsetzt, die die Bilanz nicht sieht; ein Volumenintegral von `mf.Qrh` klärt das ohne Rechenlauf |

### Was der Befund nicht ändert

Die Empfehlung. Das Optimum liegt bei rund 15 MHz, von den verfügbaren
Festfrequenzen ist **13,56 MHz die beste**, der Abstand zu 27,12 MHz ist
klein und der zu den heutigen 2 MHz groß.

---

## 5. `rfn-plasmaleitfaehigkeit-herleitung.md` — 12.11.2026

Rekonstruktion der acht `sigma_p`-Werte.

### Es gibt kein einzelnes sigma_p

Die Plasmaleitfähigkeit ist eine Funktion der Frequenz, und **genau diese
Frequenzabhängigkeit erzeugt das Optimum**. Jede Sweepzeile hat ihr eigenes
`sigma_p`, fest gepaart mit ihrem `f0` — deshalb stand der Sweep auf
*Festgelegte Kombinationen* und nicht auf *Alle Kombinationen*.

### Die Rechenkette

    n_g        = p / (k · T_g)                       Gasdichte
    v_e        = sqrt(8 k T_e / (pi m_e))            mittlere Elektronengeschwindigkeit
    nu_m       = n_g · sigma_m · v_e                 Stossfrequenz
    omega_pe²  = n_e e² / (eps0 m_e)                 Plasmafrequenz zum Quadrat
    Re sigma_p = eps0 · omega_pe² · nu_m / (omega² + nu_m²)

Mit `n_e` = 3,5e17 m⁻³, `T_e` = 4,5 eV, `T_g` = 430 K bei 0,02 mbar:
`n_g` = 3,37e20 1/m³, `v_e` = 1,42e6 m/s, `omega_pe` = 3,34e10 1/s
(f_pe = 5,31 GHz).

### Die Prüfung

Zurückgerechnet: `nu_m` = 5,64e7 1/s = **8,98 MHz**, `sigma_DC` = **172 S/m**.
Damit reproduziert die Drude-Formel alle acht Werte; die Abweichungen bis
−5,5 % stammen aus der Rundung auf ganze Zahlen in der Parameterliste
(bei 27,12 MHz wurde 17,0 auf 18 gerundet).

> **Hinter allen acht Werten steht genau eine unsichere Zahl, nämlich
> `nu_m`.** Das ist dieselbe Größe, die im geschlossenen Ausdruck für das
> Optimum steht — deshalb funktioniert dieser Ausdruck überhaupt.

Der implizierte Stoßquerschnitt ist `sigma_m` = 1,18e-19 m² = 11,8 Å²,
plausibel für Stickstoff bei 4,5 eV, aber ein Literaturmittel und keine
Rechnung.

### Empfindlichkeiten

    nu_m      ∝  p,  sigma_m,  sqrt(T_e),  1/T_g
    f_opt     ∝  nu_m
    sigma_DC  ∝  n_e  und  1/nu_m

**Die Elektronendichte geht nur in die Höhe der Kurve ein, nicht in die
Lage des Optimums.** Druck, Stoßquerschnitt, Elektronen- und Gastemperatur
verschieben das Optimum dagegen direkt.

### Zwei Verbesserungsvorschläge

**`sigma_p` als Ausdruck statt als Liste.** Beide Größen lassen sich als
Parameter schreiben, die `f0` folgen — dann muss `sigma_p` nicht mehr als
eigene Sweepzeile mitlaufen, und die Rundungsverluste entfallen. Das
beseitigt dieselbe Klasse von Buchhaltungsfehlern, die bei `P_met_ref`
zugeschlagen hat.

**Der Imaginärteil.** Oberhalb von etwa 9 MHz ist er größer als der
Realteil. Das ist der wichtigste offene Punkt des Dokuments, Einzelheiten
in Befund A5.

---

## Gegenproben gegen die lokalen Daten

Alles, was sich prüfen ließ, stimmt:

| Prüfung | Dokument | Lokal | Ergebnis |
|---|---|---|---|
| `sigma_DC` bei 0,02 mbar | 172 S/m | 173,02 S/m (Fit) | 0,6 % |
| `nu` bei 0,02 mbar | 8,98 MHz | 9,07 MHz (Fit) | 1,1 % |
| `eta` bei 13,56 MHz | 0,94212 | 0,94205 | −0,00007 |
| `eta` bei 27,12 MHz | 0,93905 | 0,93765 | −0,0014 |
| `R_Cu`, alle acht Frequenzen | siehe oben | Sweeptabelle | < 4e-5 Ω |
| Spulenminimum | 13,56 MHz, 267 °C | 13,56 MHz, 267,2 °C | exakt |
| Grenzleistung 4 MHz | 45 W | 45,5 W | ✓ |
| Grenzleistung 13,56 MHz | 77 W | 76,9 W | ✓ |


---

## 6. `rfn-netz-und-gebiet.md` — 14.10.2026

Modell `Spule_test_8.mph`, Studie 1, 4 MHz, `I0` = 5 A. **Das Dokument, aus
dem der Validierungsabschnitt der Arbeit entsteht.**

### Warum das untersucht wurde

Die Aussenflaeche des Vakuumgebiets traegt eine magnetische Isolierung,
physikalisch also eine ideal leitende Huelle um die Spule. Sie traegt
Bildstroeme, verdraengt das Feld und senkt die Induktivitaet. Die Stoerung
skaliert mit (R_maj/R_air)³ — bei R_air = 80 mm sind das rund 4,6 Prozent,
dieselbe Groessenordnung wie der Effekt der Molybdaenblende.

### Gebietskonvergenz, Ansatz y = y_inf − k/R³

| Paar | R_inf [mΩ] | L_inf [µH] | P_inf [mW] |
|---|---|---|---|
| 80 / 160 | 130,629 | 1,9548 | 133,92 |
| 160 / 200 | 130,655 | 1,9545 | 137,12 |
| 200 / 300 | 130,532 | 1,9521 | 132,96 |
| 200 / 300 netzkorrigiert | 130,690 | 1,9548 | 134,42 |

**Grenzwerte: R = 130,66 mΩ (Streuung 0,047 %), L = 1,9547 µH (0,015 %),
P_blende rund 135 mW (2,4 %).**

> Der Exponent drei war **nicht angepasst**, er folgt aus dem Bildladungsbild.
> Drei unabhaengige Paare ueber einen Radienbereich von 80 bis 300 mm, also
> einen Faktor 64 im Stoerterm, liefern denselben Grenzwert.

Dass `P_blende` mit 2,4 Prozent streut, waehrend R und L auf Promille
zusammenliegen, zeigt: dort limitiert nicht mehr das Gebiet, sondern das
Netz der Blende selbst.

### Korrektur der September-Zahlen

| Groesse | September | Version 8 | extrapoliert | Abweichung V8 |
|---|---|---|---|---|
| R | 125,4 mΩ | 128,28 | 130,66 | −1,8 % |
| L | 1,941 µH | 1,8894 | 1,9547 | −3,3 % |
| P_blende | — | 105,60 mW | rund 135 | −21,8 % |

Alle bisherigen EM-Werte waren systematisch zu klein. Die Blende sitzt im
Rueckflusspfad unter der Spule, und genau den hatte die Isolierungskugel
bei 80 mm zusammengedrueckt. **Die Temperaturen sind davon nicht
betroffen** — 29 mW zusaetzliche Blendenverluste gegen 60 W Wandleistung
sind 0,05 Prozent.

### Gewaehlte Produktionseinstellung

`R_air` = 300 mm, `h_vak_max` = 40 mm. Restfehler rund 0,2 % in `L`. Diese
Einstellung ist zugleich **guenstiger** als der alte Stand: 459 657
Elemente in 286 s gegen 572 777 in 383 s. Die Vergroeberung im Fernfeld
spart mehr, als die Vergroesserung des Gebiets kostet.

### Validierung der Impedanzrandbedingung

Gepruefte Frage: kann die Impedanzrandbedingung die Volumenrechnung
ersetzen? Die Blende ist der strenge Testfall — 0,3 mm Dicke bei 58,2 µm
Skintiefe sind 5,15 Skintiefen, also am unguenstigen Rand des
Gueltigkeitsbereichs.

| Variante | R [mΩ] | L [µH] | P_blende [mW] |
|---|---|---|---|
| Volumen, 4 Lagen à 15 µm | 130,49 | 1,9511 | 152,48 |
| Impedanz, Oberflaechennetz 0,84 mm | 130,48 | 1,9510 | 185,24 |
| Impedanz, Oberflaechennetz 0,50 mm | 130,45 | 1,9516 | 178,41 |

**Die Rueckwirkung auf die Spule wird exakt reproduziert** — R weicht um
0,008 %, L um 0,005 % ab. **Die Oberflaechenverluste liegen dagegen 17 bis
22 % zu hoch**, mit einer Konvergenzordnung von nur h^0,45. Fuer fuenf
Prozent Restfehler waere ein Oberflaechennetz von 0,03 mm noetig.

Die Ursache ist nicht die Plattendicke, sondern die **Kante**: innerhalb
von fuenf Skintiefen um die Aussenkante sind beide Flachseiten nur eine
Plattendicke voneinander entfernt, dort bricht die Annahme des
halbunendlichen Leiters zusammen. Der Streifen umfasst 2,4 % der Flaeche.

**Daraus die Arbeitsteilung:** Die Blende bleibt im Volumen. Die
Aluminiumteile bekommen die Impedanzrandbedingung — dort liegen die
Wandstaerken bei 33 Skintiefen, und die Verluste sind thermisch
bedeutungslos. Konsequenz: am Aluring gehoeren die realen Kantenradien von
0,2 bis 0,5 mm ins Modell, **scharfe Kanten sind hier nicht die
konservative Vereinfachung, sondern die Fehlerquelle**.

### Drei Arbeitsregeln, die weit ueber diesen Fall hinausgehen

1. **Jeden Test mit einem einklammernden Paar planen, nie mit einem
   einzelnen Punkt.** Zwei Konfigurationen konvergieren reproduzierbar
   nicht, ohne dass daran etwas falsch waere. Ein gescheiterter Lauf ist in
   diesem Modell normal.
2. **Die Elementzahl pro Gebiet messen, nicht schaetzen.** Netz 1 →
   Statistiken mit Gebietsauswahl. Elf Klicks haben gefunden, was drei Tage
   Vermutungen nicht gefunden haben: ein einziger Groessenknoten erzeugte
   21 von 22,6 Millionen Elementen.
3. **Feine Groessenknoten wirken nicht nur in ihrem Gebiet.** Jede geteilte
   Flaeche traegt das Netz ins Nachbargebiet.

### Nebenbefund zur Loeserbewertung

Ein Lauf mit relativem Residuum 0,13 galt COMSOL als nicht konvergiert, R
und L stimmten darin aber auf fuenf Stellen mit dem konvergierten Lauf
ueberein. Zusammen mit dem Konvergenzverhalten der A-Formulierung bei
4 MHz heisst das: **`LinErr` ist in diesem Modell die aussagekraeftige
Groesse, `LinRes` wird vom Skalenbruch verseucht.**

---

## 7. `rfn-comsol-v12-unterring.md` — 03.11.2026

Die Spezifikation des **aktuellen Hardwarestands**. Vollstaendig
ausgewertet in `../LIESMICH_modelle.md` unter Modell C — dort stehen die
Glimmerscheibe, der neue Al-6082-Unterring, die vier geplanten Laeufe und
der Nachweis, dass V12 nie gerechnet wurde.

Kurz: GFK-Traeger und Edelstahlring werden ein Aluminiumteil, die Blende
wird durch 0,15 mm Glimmer isoliert, sechs statt drei Schrauben. Der
Kontaktwiderstand an den beiden trockenen Glimmerflaechen wirkt wie
zusaetzliche 2,0 mm Glimmer und ist damit wichtiger als die Scheibe selbst.
