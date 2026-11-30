# ABEP Koppeltest – Gesamtzusammenfassung RFN, COMSOL und Aufhängung

Stand 28.11.2026 · Konrad Wehkamp

## Überblick

Ziel ist der Koppeltest des selbst entwickelten RF-Neutralisators (RFN, RIT4-Größe) mit dem RIT10-Gitterionentriebwerk im Vakuumtank, als Teil der Masterarbeit zum luftatmenden Triebwerk (ABEP, PTRA an JLU Gießen und THM). Seit September 2026 laufen dafür drei Stränge parallel: die COMSOL-Simulation des RFN (erst elektromagnetisch, dann thermisch), die Konstruktion des RFN selbst bis zum Zeichnungssatz v14 und die Aufhängung für den Koppeltest im Tank.

Betreut wird das Spezialisierungsprojekt von Jana Zorn (I. Physikalisches Institut, AG Ionentriebwerke, JLU). Eine erste RFN-Version läuft bereits real; die Simulation dient der Auslegung der neuen Version und der Werkstoffwahl, nicht als Urteil über den bestehenden Aufbau.

**Werkzeuge und Arbeitsumgebung**

- COMSOL Multiphysics 6.2 nur auf einem Campus-Rechner mit geteilter Lizenz; STEP-Import funktioniert dort nicht, Geometrie wird deshalb parametrisch aus Polygonen, Parametern und Kurven aufgebaut. Punktlisten werden in Metern geliefert.
- Automatisierung über Python und MPh (venv unter `%USERPROFILE%\rfn_sim\venv`, mph 1.4.0). Modelle und Skripte liegen auf `Y:\Zwischenspeicher\Konrad\COMSOL-ABEP\`. Arbeitsregeln: nie das Original anfassen, nur eine COMSOL-Session, Session immer sauber schließen.
- CAD in Autodesk Inventor, Versionierung im GitHub-Repo `konradweh/ABEP_Koppeltest` (Hauptstand auf Master, Varianten in eigenen Branches).

**Fester Betriebspunkt der Simulation** (sofern nicht anders angegeben): f = 4 MHz, I₀ = 5 A Scheitelwert, P\_wand = 60 W Plasmaleistung auf die Glasinnenwand, T\_amb = 293,15 K. Die 4 MHz sind die geplante Frequenz des eigenen RFN und weichen bewusst von Dietz et al. 2020 (2,4 MHz) und Zorn et al. 2025 (1,3 bis 2 MHz) ab.

## Zeitlicher Ablauf

In knapp drei Monaten ist das Modell von einer Platzhalterspule (10 Windungen, 5 mm Radius) zu einem gekoppelten EM-Thermik-Modell des kompletten RFN mit Plasmagebiet gewachsen. Die Tabelle läuft chronologisch, damit sich der Weg nachlesen lässt.

| Datum | Schritt | Ergebnis in einer Zeile |
| --- | --- | --- |
| 10.09. | `Spule_test_1.mph`, Platzhalterspule | erste fehlerfreie Lösung, 892.457 Elemente, Randschichten für den Skineffekt |
| 19.09. | Startprompt MPh-Automatisierung | Lizenzregeln festgelegt: Kopie statt Original, eine Session, sauber schließen |
| 22.09. | MPh-Skript `rfn_coil_teil1.py`, Wärmekopplung per GUI, reale Spule (N 5,9, Draht Ø3) | R\_coil 57,6 mΩ, 3 % über Handrechnung; Erkenntnis, dass MPh Knoten über Label statt Tag sucht |
| 23.09. | Glasgefäß parametrisch (`Spule_test_5`), Spule 1 mm vom Glas | mit 60 W Wandleistung erstmals Glas 381 °C |
| 30.09. | Version 6, Briefing für die Betreuung | R 125,4 mΩ, L 1,941 µH, Spule bis 336 °C (später korrigiert); Coil-Klemmengrößen als falsch erkannt |
| 07.10. | Version 7/8 mit Mo-Blende und GFK-Unterlegring, Sensitivitätsstudie (11 Varianten) | GFK über Tg in jedem Fall; T ∝ P^¼ auf 1,2 % bestätigt |
| 08.10. | Gebietskonvergenz, Impedanz-RB, Version 9 mit Glaskragen | Vakuumkugel 80 mm machte L 3,3 % zu klein; Grenzwert 130,66 mΩ / 1,9547 µH |
| 11.10. | Index-Dokument, untere Dichtstelle | Maßkette mit Passscheibe, O-Ring 54 × 1,5 FFKM |
| 14.10. | Version 10 mit 11 Gebieten | Netzfalle 22,7 Mio. → 1,26 Mio. Elemente |
| 15.–20.10. | Löserbefund | iterativer Löser lieferte halbe Induktivität; V10-Matrix singulär, Spule rechnete kapazitiv; Abhilfe σ\_vak |
| 21.–22.10. | EM V10, Strahlungs-Referenzfall, Thermik V10 | L 1,483 µH mit Alu-Ring und Blech; S2S-Strahlung auf 1 % validiert |
| 23.–24.10. | neue untere Aufnahme v11, Spulenstäbe, Abdeckbleche | Edelstahlring, GFK-Träger, radialer O-Ring, Blende Ø72 |
| 27.10. | EM und Thermik V11 (adiabat) | R\_Spule 127,6 mΩ; adiabat liegen beide GFK-Teile über Tg |
| 28.10. | Hohlraum-Befund, Kontakt-Sweep, Macor | innere Strahlungsmaßnahmen wirkungslos, nur Ausgänge nach außen zählen |
| 29.10. | Abgleich mit Messpunkten, Labormodell, Entwurf V12 | 60 W Wandleistung war zu hoch; Wege A und B für die untere Baugruppe |
| 02.–03.11. | Alu-Unterring V12, Lastfall-Kopplung, fehlende EM-Wärmequelle gefunden | Verankerung mit η 0,9 / f\_wand 0,22 trifft 5 von 5 Beobachtungen |
| 04.11. | Weg B gerechnet, Plasmagebiet im Feldmodell, SHV-Pfad | Weg B hält 150 W; η 0,9 entspricht σ\_p ≈ 220 S/m |
| 04.–06.11. | Frequenzvariation 2 bis 40,68 MHz, Thermik-Stillstand gelöst | Minimum P\_ohm bei 15,1 MHz; Fehler war eine verschachtelte parametrische Lösung (Faktor 29) |
| 07.11. | Präsentationsgliederung, LXCat-Stoßquerschnitte, Plotskript | f\_opt für Luft je nach Datensatz 14,5 bis 19 MHz |
| 10.11. | 41-Punkt-Sweep, Annahmen-Audit, σ\_vak-Konvergenz | Schließprobe 0,034 %; Spule minimal bei 13,56 MHz; Grenzleistung Weichlot 46 → 77 W |
| 11.11. | Druckvariation 0,01 und 0,04 mbar | f\_opt 8,0 / 17,2 / 32,5 MHz, Verhältnis 4,06 bei Druckverhältnis 4 |
| 12.–16.11. | σ\_p-Herleitung, Hochdruck-Abschätzung, Federn und PEEK, GFK-Lippe (FEM), Zeichnungssatz V12 | Gewindebuchse M4/M2, Feder 14 N bei 5,0 mm, Freistich 0,15 an der Lippe |
| 17.11. | Aufhängung Koppeltest bewertet, Zeichnungssatz (6 Blätter) | Stifte, Passungen und Verstellwege festgelegt |
| 20.–23.11. | Zeichnungssatz v13, Stäbe dünn/dick, Endgeometrie v13, COMSOL-Anleitung v13, HV-Review | Betreuerin: dünne Stäbe riskieren; STEP-Import am Campus-Rechner geht nicht |
| 24.11. | EM-Lauf v13 dünn/dick, Blendenklemmung, Frontplatte | η bei 13,56 MHz dünn 0,946; Koppeltest-Aufhängung ist fast adiabat |
| 25.11. | h\_anb-Sweep für den Koppeltest, Alu-Frontplatte v2, Zeichnungssatz v14 | bei h 280 ist der GFK-Ring oben mit 158 °C bindend |
| 26.11. | Thermikreihe v13 dünn, Aufhängung Blatt 000 v3 | Grenzleistung 46,0 W (4 MHz) und 77,7 W (13,56 MHz) |
| bis 28.11. | Nachtsweep über 5 Drücke, Drehpunkt unter die Blende | Optimum wandert mit dem Druck; Blende bleibt beim Drehen auf ±0,05 mm stehen |

## RFN-Konstruktion

Der aktuelle Hauptstand ist die dünne Variante v13 auf `main` mit Aluminium-Unterring (Weg B), Glimmerstäben mit 0,9-mm-Steg und Zeichnungssatz v14. Simulation und Konstruktion haben sich gegenseitig getrieben: Fast jeder Umbau unten am Glas kam aus einem Thermikbefund.

### Entwicklung der unteren Aufnahme

| Stand | Aufbau unten | Auslöser |
| --- | --- | --- |
| bis v10 (Okt.) | Ring\_unten aus Alu, Isolierring, axialer FFKM-Dichtring 54 × 1,5 in Nut, Mo-Blende 0,3 mm, GFK-Unterlegring | ursprünglicher Aufbau |
| v11 (23.10.) | Edelstahlring 1.4301, GFK-Träger, Klemmring 1.4301, radialer O-Ring 61,5 × 2,65 FFKM am Glasfuß, Blende Ø72 × 0,5 als Wechselteil | Blende direkt unter dem Glas, neue Dichtstelle |
| v11/v9 GFK oben (24.10.) | GFK-Ring oben mit 1,2-mm-Lippe bis r 27, Spulenstäbe stehen auf der Lippe | Ring drückt wieder breit auf den Glasfuß (643 mm²) |
| V12 / Weg B (02.11.) | Träger und Edelstahlring als ein Drehteil aus EN AW-6082 T6, Glimmerscheibe 0,15 mm isoliert die Blende, 6 × M2 zur Frontplatte | Thermik: GFK-Träger war der Korken im Wärmepfad |
| V12b–d (15.11.) | PEEK-Gewindebuchsen M4/M2 für die Blendenschrauben, Federn 14 N, Distanzhülse 6,8 mm | Pressitz-Buchse hätte zu wenig Auszugskraft |
| v13 (20.–23.11.) | GFK-Ring mit Freistich 0,15 (Auflage nur Ø55–Ø57), Glimmerstäbe 5 × 3 × 34, Spule neu gewickelt | Lippe soll mittig auf die Dichtfläche drücken (FEM 16.11.) |
| v13b (22.11.) | Unterring-Bohrung durchgehend Ø62,2 H9 | Spalt am O-Ring 0,1 statt 0,3 radial |
| v14 (25.11.) | Tasche Ø74 H11, Glimmerscheibe Ø73,5, Kanten R0,25/R0,3, M3-Sacklöcher statt Durchgang | HV-Review: Isolationsspalt Blende–Masse von 0,3 auf rund 2 mm |

### Spule und Spulenstäbe

- Spule (v13 dünn): Kupferdraht Ø3, Drahtmitte r 28,67 (Ø57,34), 5,911 Windungen, Steigung 5 mm, rechtsgängig, Wendelanfang bei 140°, Unterkante 0,3 mm über der Lippe. Untere Zuleitung bei 140° auf r 32,07, obere bei 108° auf r 28,67.
- Die dicke Variante v13c (Stäbe 4 mm, Steg 2,0, Spule r 29,77) liegt im Branch `staebe-4mm` als Alternative. Abstand Draht–Glas dort 2,17 statt 1,07 mm.
- Spulenstäbe aus glasgebundenem Glimmer (Muskovit), vier Stück bei 32°/122°/212°/302°, gerade Nuten 3,3 breit, Teilung 5. Die Wendelnut ist entfallen, weil der Draht bei 1,6° Steigungswinkel über 5 mm Stabbreite nur 0,14 mm wandert. Die Stäbe isolieren nichts, die Windungsisolation übernimmt das Vakuum.
- Im Review empfohlen: Nutbreite 3,5 statt 3,3 für eine handgewickelte Spule, Steg 0,9 ±0,05 gegen den realen Glasaußendurchmesser prüfen, Ersatzsatz mitbestellen.

### Kraftpfad, Federn, Buchsen

- Kraftpfad: Feder → GFK-Ring oben → Glasfuß → Blende → Klemmring → 6 × M2 → PEEK-Buchsen → Unterring → 9 × M3 → Feder. Die Distanzhülse ist fester Anschlag, die Federkraft hängt deshalb nicht am Anzugsmoment.
- Federn: 1.4310, Draht 0,8, Dm 6,2, 3,25 federnde Windungen, L0 7,95, 14 N bei 5,0 mm (126 N gesamt, Streuung 100 bis 155 N). Hülse 6,8 ±0,02.
- O-Ring-Reibung: Die Federn können das Glas nicht durch den O-Ring ziehen. Das Glas wird von Hand bis auf die Blende gedrückt, danach Messuhrkontrolle mit etwa 50 N (mehr als 0,02 mm Weg heißt, es saß nicht).
- PEEK-Buchse: Anzug 0,01 bis 0,02 Nm. Oberhalb von etwa 110 W wird die Blende so warm, dass PEEK kriecht und die Blende abheben kann. Vorgeschlagene Alternativen: ZrO2-Senkschrauben direkt im Alu, Torlon oder Vespel, oder ein Zuganker nach Kontaktbolzen-Prinzip mit Al2O3 nur auf Druck.
- GFK-Lippe (FEM 16.11.): Spannungen nur einige MPa. Ohne Freistich landete die Kontaktkraft außen bei r ≈ 31 statt mittig auf der Dichtfläche, deshalb der 0,15-mm-Freistich ab Ø57.

### Hochspannung (Review 23./24.11.)

| Stelle | Abstand | Stand |
| --- | --- | --- |
| untere Zuleitung außen an Windung 2–5 | 0,40 mm | offen, Vorschlag: auf r 36–37 nach außen führen, Al2O3-Rohr |
| Blendenrand zur Taschenwand | 0,30 → 2,0 mm | mit Tasche Ø74/Ø76 behoben |
| Lasche Klemmring im Freistich | 0,5 mm | offen, jetzt engster Blende-Masse-Spalt |
| M2-Schraubenspitze zum Bohrungsgrund | 0,62 mm | offen, entfällt mit Keramikschrauben oder Zuganker |
| Kontaktbolzen zum Unterring | 1,4 mm | offen |

HV und RF nur unterhalb von etwa 1e-4 mbar einschalten, nicht beim Abpumpen. Isolationsprüfung mit mindestens 2 × U\_Blende statt 500 V.

### Zeichnungssätze

- RFN: V12b bis V12d (14 Blätter, 15.11.), v13 und v13b (13 Blätter, 20./22.11.), v14 (25.11.). Erzeugt mit OCP-HLR, reportlab und automatischer Text-gegen-Linie-Prüfung; DXF-Export für V12d.
- Konventionen: Hinweise als nummerierte, knappe Stichpunkte, nur das Loch beschreiben, keine Verfahren vorgeben; echte A3/A4-Blätter, Maße waagerecht, Toleranzen direkt am Maß.
- Bekannter Mangel: Auf Blatt 106 und 111 liegen alte Texte unter weißen Abdeckungen. Vor dem Versand flach neu rendern.

## COMSOL: Modellaufbau, Werkzeugkette und Löserbefunde

Das Produktionsmodell ist ein 3D-Modell in COMSOL 6.2 aus Magnetfeld im Frequenzbereich (mf), Wärmetransport in Festkörpern (ht) und Oberfläche-zu-Oberfläche-Strahlung (rad), dazu ein Plasmagebiet mit Drude-Leitfähigkeit. Der Weg dorthin hat viele Fallen offengelegt, die hier als Lehren gesammelt sind, weil sie in den Methodenteil der Arbeit gehören.

### Modellstände

| Datei | Inhalt |
| --- | --- |
| `Spule_test_1` bis `_5` | Platzhalterspule, dann reale Spule und parametrisches Glasgefäß |
| `Spule_test_6` | Version 6, Spule und Glas, Stand 30.09. |
| `Spule_test_7c` / `_8` | plus Mo-Blende und GFK-Unterlegring; `_8` ist Basis der Sensitivitätsstudie und bleibt als Referenzmodell (R\_air 80, direkter Löser) unverändert |
| `Spule_test_9`, `_9b` | Produktionsstand R\_air 300 mit Glaskragen; `_9b` Validierung der Impedanz-RB |
| `Spule_test_10` | 11 Gebiete mit Alu-Ring\_unten und Abdeckblech, σ\_vak eingeführt |
| `Spule_test_11` | neue untere Aufnahme v11 |
| `Spule_test_12_lastfall` | gekoppelte Lastdefinition, Hand-Wärmequellen, Plasmagebiet, SHV-Pfad |
| `Spule_test_14_alu_unterlegring` | Alu-Variante, Thermik-Stillstand gelöst |
| `Spule_test_15_thermik` | verkettete Studie 3, 41-Punkt-Sweep, Frequenzreihe |
| `Spule_test_16_sigmavak` | σ\_vak-Konvergenztest |
| `Spule_test_19_neueSpule` | Ring und Helix v13 (dick, dann dünn) |
| `Spule_test_21_neueFrontplatte` | h\_anb-Sweep für den Koppeltest |

### Geometrie und Netz

- Geometrie rotationssymmetrisch als Polygone in Arbeitsebenen, dann um z gedreht. Koordinaten: z\_COMSOL = z\_Konstruktion − 27,35 (ab v11), Glasboden bei −26,85. Punktlisten immer in Metern.
- Kein STEP-Import am Campus-Rechner. Die Spule ist eine Helix (Variante B); für die Spule mit Zuleitungen gibt es einen Sweep über zehn parametrische Kurven (Variante C, 8677,5 mm³), der noch nicht eingebaut ist.
- Vakuumkugel R\_air 300 mm mit Fernfeldelementen 40 mm. Restfehler rund 0,2 % in L. Mit 80 mm drückte die magnetische Isolierung (wirkt wie eine ideal leitende Hülle) L um 3,3 % und die Blendenverluste um 22 %.
- Randschichten Spule: zuletzt 7 Lagen, erste 2,5 µm, Faktor 1,7 (Skintiefe Cu bei 4 MHz 32,6 µm). Ohne Randschichten werden die Kupferverluste um Faktor 8 zu klein, L bleibt gleich.
- Blende im Volumen mit 4 Randschichten ab 15 µm. Passive Metalle (Unterring, Klemmring, Abdeckblech) über Impedanzrandbedingung. Die Validierung an der Blende ergab R und L auf 0,01 % gleich, die Oberflächenverluste aber 17 bis 22 % zu hoch (Kanteneffekt).
- `Lösche Details` nicht anfassen: Mit 1e-5 m wuchs das Netz von 496.000 auf 31,5 Mio. Elemente. Toleranz muss unter dem 0,15-mm-Spalt Glas–Alu bleiben.
- Die Elementzahl pro Gebiet messen, nicht schätzen. Ein einziger Größenknoten in einer Vakuumtasche erzeugte 21 der 22,7 Mio. Elemente.

### Physik und Lastdefinition

- Leistungskette seit 03.11.: P\_ohm = (1 − η\_k)·P\_in, P\_wand = η\_k·f\_wand·P\_in, I\_spule = I\_ref·√(P\_ohm/P\_met\_ref) mit I\_ref = 5 A Amplitude. P\_met\_ref ist der gesamte Metallverlust (Kupfer plus Ränder) bei 5 A und muss für jede Frequenz und jede Geometrie neu bestimmt werden.
- Die Multiphysik-Kopplung `emh1` bleibt aus. Drei Handknoten ersetzen sie: `hs1` (Spule, mf.Qrh), `hs2` (Blende, mf.Qrh), `bhs1` (mf\_aktiv\_raender, mf.Qsrh). Mit `emh1` zählt das Modell doppelt und nimmt die Scheinleistung des Vakuums mit.
- Bis 03.11. fehlte die EM-Wärmequelle in der Thermik ganz. Aufgefallen ist das erst, als der Strom an die Leistung gekoppelt wurde und statt 1,6 W bis zu 24 W Metallverlust auftraten.
- Plasmagebiet: Innenkontur des Glases, 59.347 mm³, mit sigma\_p elektrisch und Vakuumwerten thermisch. Seine Leistung geht über P\_wand auf die Glasinnenwand.
- SHV-Pfad als Randwärmequelle Qb = −h\_shv·(T − T\_shv) auf den Stirnflächen der Spule, h\_shv = 296 (Edelstahlstift, pessimistisch).

### Die Regularisierung σ\_vak

Ab Version 10 war die Matrix im Vakuum singulär, und die Spule rechnete kapazitiv (L = −650 µH, Z = 16.339 Ω bei −89,9°). Eine künstliche Vakuumleitfähigkeit liefert den fehlenden Diagonalterm.

- σ\_vak = 0,5 S/m ist die Produktionseinstellung. Dort schließt die Energiebilanz an allen acht Frequenzen besser als 0,1 %.
- Bei 0,05 S/m wächst der Bilanzfehler monoton von 0,17 % (2 MHz) auf 10,6 % (40,68 MHz). Lage des Optimums und Rangfolge der Frequenzen bleiben gleich.
- P\_vak ist keine Verlustleistung. Sie skaliert mit σ\_vak^−0,9 und gehört zum Nullraum der ungeeichten A-Formulierung. Nur die Einzelintegrale über die realen Werkstoffe zählen.
- Saubere Alternative für die Arbeit: `Eichfixierung für das A-Feld`, kostet eine Unbekannte je Knoten.

### Studienaufbau, der rechnet

- Studie 1: Analyse der Spulengeometrie + Frequenzbereich (rund 1,44 Mio. FHG, MUMPS out-of-core, 6 bis 9 min je Punkt).
- Studie 2: Frequenz-Stationär, mf abgehakt, ht und rad an, Werte der nicht gelösten Variablen aus einer einfachen Lösung von Studie 1 (rund 316.000 FHG, rund 2 min).
- Studie 3 (Serien): Parametrischer Sweep über allen Schritten mit festgelegten Kombinationen (f0, sigma\_p, eta\_k, P\_met\_ref). Eine verschachtelte parametrische Lösung als Eingang erzeugte 19 kW Randwärme statt 3,6 W.
- Thermik stationär mit Rampe über P\_wand, relative Toleranz 0,01 im Knoten `Stationärer Löser`, vollständig gekoppelt, direkt, Jacobi-Beitrag der Strahlung auf `Nur lokale Beiträge`.
- In jeder Zeile laufen zwei Proben mit: Schließprobe P\_Cu + P\_Ränder = (1 − η\_k)·P\_in und Bilanzprobe P\_Plasma + P\_Cu + P\_Ränder = P\_in.

### Lehren in Kurzform

1. Klemmengrößen des Coil-Features waren bei R\_air 80 unbrauchbar (VCoil 1,06e5 V). R und L deshalb aus Feldintegralen: R = 2P/I₀², L = 4W\_m/I₀². Bei R\_air 300 trifft `mf.LCoil_1` die Feldenergie auf 0,16 %.
2. Iterativer Löser mit Faktor 20 im Fehlerschätzer lieferte die halbe Induktivität bei scheinbar guter Konvergenz. Weder LinErr noch LinRes tragen allein; jedes Ergebnis braucht einen unabhängigen Vergleich.
3. Materialien immer durch Duplizieren eines Bibliotheksmaterials anlegen. Ein leeres Material machte Studie 1 unkonvergent.
4. Strahlung braucht Opazität, Umgebungstemperatur und die Kopplung `htrad1`. Ein Kopplungsknoten, der vor dem Setzen von ht angelegt wurde, bleibt tot, bis man ihn löscht und neu anlegt. Prüfstein ist `Thermische Isolierung 1` mit dem Vermerk „überschrieben“.
5. Ein nachgeordneter Opazitätsknoten überschreibt den vorderen. Glas und Blende standen versehentlich auf transparent, Glas lief dadurch auf 2634 K.
6. COMSOL teilt rotierte Flächen in vier Viertel. Auswahlen deshalb als Zylinder- oder Box-Auswahl bauen, nie anklicken. Die h\_anb-Auswahl enthielt lange nur ein Viertel der Fläche.
7. Fest eingetippte Rand- und Gebietsnummern (`hf2`, `dsurf6`, `opac2`, `box1`) verrutschen bei jeder Geometrieänderung.
8. Ein Fall ist erst ein Fall, wenn alle seine Parameter in derselben Sweepzeile stehen. Die Ist-Zustand-Spalte schaltete nur die Thermik um, nicht die Leitfähigkeit des Rings.
9. Knotenextrema taugen nicht zum Vergleichen von Modellständen; Mittelwerte über `aveop` sind robust.
10. MPh sucht Knoten über das Label, die Java-API über den Tag. Lizenzregeln: nur Kopien bearbeiten, eine Session, immer sauber beenden. Nie zwei Dinge gleichzeitig ändern, Werte mit Enter bestätigen.

## COMSOL: Elektromagnetische Ergebnisse

Die Kernaussage: Der ohmsche Restverlust hat bei 0,02 mbar ein Minimum um 15 MHz, von den Festfrequenzen ist 13,56 MHz die beste, und das Optimum wandert proportional zum Druck. Der Spulenwiderstand selbst liegt stabil beim 2,28-fachen der Einzeldrahtformel (Proximity-Effekt).

### Spule bei 4 MHz über die Modellstände

Fest: f 4 MHz, I₀ 5 A Scheitelwert, kein Plasma (bis V11).

| Stand | R\_Spule \[mΩ\] | L \[µH\] | weitere Verluste | Bemerkung |
| --- | --- | --- | --- | --- |
| Handrechnung Einzeldraht | 55,3 | 2,03 (Wheeler) / 2,039 (Nagaoka) | – | freie Spule N 5,9, R 28,6, p 5 |
| V6 (30.09.) | 125,4 | 1,941 | – | R\_air 80 mm, zu klein, überholt |
| V8/V9 extrapoliert | 130,66 | 1,9547 | Blende 152 ± 15 mW | R\_air → ∞, Konvergenznachweis |
| V10 (21.10.) | 125,8 | 1,483 | Alu 434 mW, Mo 11 mW, R\_ges 161,5 mΩ | Abdeckblech und Alu-Ring senken L um 24 % |
| V11 (27.10.) | 127,6 | 1,4751 | Stahl 243 mW, Blech 242 mW, R\_ges 167,3 mΩ | Edelstahlring statt Alu |

Drei unabhängig aufgebaute Modelle (V8, V10, V11) liegen beim Spulenwiderstand innerhalb von 1,5 %. Der Verlustdichteplot zeigt das helle Band auf der glaszugewandten Innenseite jeder Windung. Die Tischmessung (2 MHz, 10 bis 12 A RMS, 100 bis 110 °C in Luft) passt mit 9 bis 13 W Modellverlust gegen 11 bis 16 W Wärmebilanz innerhalb von 30 %.

Der Wert R\_Coil = 1,07 Ω aus Dietz et al. 2020 taugt nicht als Vergleich: Er ist ein Eingabeparameter des globalen Plasmamodells, nicht der Wechselstromwiderstand einer Helix.

### Frequenzreihe mit Plasma (Alu-Unterring, 0,02 mbar)

Fest: P\_in 150 W, I\_ref 5 A, σ\_vak 0,5 S/m, n\_e 3,5·10¹⁷ m⁻³, T\_e 4,5 eV, T\_gas 430 K, Geometrie v13 dünn (R\_maj 28,67). In Klammern der alte Stand `Spule_test_15` (R\_maj 28,6).

| f \[MHz\] | σ\_p \[S/m\] | η\_k | P\_met\_ref bei 5 A \[W\] | P\_ohm bei 150 W \[W\] | I\_Spule \[A Amplitude\] |
| --- | --- | --- | --- | --- | --- |
| 2 | 164 | 0,7639 (0,7545) | 1,3122 | 35,4 | 26,0 |
| 3 | 155 | 0,8463 (0,8393) | 1,6161 | 23,1 | 18,9 |
| 4 | 144 | 0,8857 (0,8800) | 1,8692 | 17,1 | 15,1 |
| 6 | 120 | 0,9207 (0,9163) | 2,2802 | 11,9 | 11,4 |
| 10 | 78 | 0,9411 (0,9373) | 2,9174 | 8,8 | 8,7 |
| 13,56 | 54 | 0,9460 (0,9421) | 3,3691 | 8,1 | 7,8 |
| 27,12 | 18 | 0,9439 (0,9391) | 4,6515 | 8,4 | 6,7 |
| 40,68 | 8 | 0,9327 (0,9264) | 5,6242 | 10,1 | 6,7 |

- L fällt mit steigender Frequenz von 1,488 auf 1,338 µH (test\_15), weil die Metalle mit kleinerer Eindringtiefe mehr Fluss verdrängen. v13 dünn: 1,4245 µH bei 13,56 MHz.
- R\_Cu folgt f^0,465 statt f^0,5, weil die Spule bei niedriger Frequenz noch nicht ganz im Skinregime ist.
- Verlustaufteilung bei 4 MHz (Edelstahl-Variante): Kupfer 62 %, Edelstahlring 30 %, Klemmring und Blech 8 %. Bei 40,68 MHz trägt der Edelstahlring 45 %. Ein Alu-Unterring senkt den Metallverlust um 15 bis 32 % und hebt η um 2 bis 3,5 Prozentpunkte.
- Die Ist-Zustand-Reihe mit Edelstahlring ist in der aktuellen Datei nicht bestätigt und entfällt, weil Aluminium gebaut wird.

### Das Optimum in geschlossener Form

Mit R\_ind ∝ ω²·Re σ\_p und R\_Spule ∝ ω^α folgt

```latex
\omega_{opt} = \nu_m \sqrt{\frac{2-\alpha}{\alpha}}
```

Mit α = 0,465 sind das 1,82·ν\_m, also 16,6 MHz gegen 15,1 MHz aus den Rechenpunkten. Elektronendichte und Spulengeometrie kommen darin nicht vor, deshalb gilt f\_opt ∝ p. Das Optimum ist flach, zwischen 10 und 27 MHz liegt alles innerhalb von 10 %.

### Druck und Stoßquerschnitt

| p \[mbar\] | f\_opt Vollmodell \[MHz\] | P\_ohm bei 150 W am Optimum \[W\] | Bemerkung |
| --- | --- | --- | --- |
| 0,01 | 8,0 | 11,65 | σ\_p skaliert, nicht gemessen |
| 0,02 | 15–17 | 8,6 | Basis der Plasmamessung |
| 0,04 | 32,5–33 | 6,32 | 27,12, 33 und 40,68 MHz innerhalb von 2 % |
| 0,07 | ≥ 40,68 | 5,09 | Optimum außerhalb des Bereichs |
| 0,1 | ≥ 40,68 | 4,98 | σ\_p skaliert, nicht gemessen |

- Verhältnis der Optima 0,04/0,01 mbar: 4,06 bei Druckverhältnis 4. Gleichstand 13,56 und 27,12 MHz bei etwa 0,023 mbar.
- LXCat (8 Datensätze, Maxwell-gemittelt, 79 % N₂ / 21 % O₂): f\_opt für Luft 14,5 bis 19 MHz. Der bisherige Schätzwert liegt in dieser Spanne, ein Faktor zwei Korrektur gibt es nicht. Ob 13,56 oder 27,12 MHz besser ist, hängt an der Wahl elastischer oder effektiver Querschnitte.
- Ersatzmodell für η über f und p: ρ = K·ν·f^(2−α)/(f² + ν²), η = ρ/(1+ρ), K 9,04, α 0,463, ν = 453,74·p MHz (p in mbar). Trifft η auf unter 2 Prozentpunkte.
- Im Modell fehlt bisher der Imaginärteil der Plasmaleitfähigkeit (ε\_r des Plasmas). Oberhalb von etwa 9 MHz ist er größer als der Realteil, die echte Eindringtiefe bleibt dann bei rund 9 mm.

### Plasmakopplung aus der Thermik

Die Verankerung an fünf beobachteten Temperaturen verlangt η = 0,85 bis 0,95. Im Feldmodell entspricht η = 0,9 einem σ\_p von rund 220 S/m und damit n\_e ≥ 3,9·10¹⁷ m⁻³. Aus den Plasmamessdaten folgt bei 4 MHz η = 0,852, also zwei unabhängige Wege 5 % auseinander.

### Was das EM-Modell nicht enthält

- Kapazitive Einkopplung (wächst mit ωCU², relevant bei 27 und 40 MHz).
- Eigenresonanz der Wicklung, geschätzt 29 bis 41 MHz. Vor jeder Empfehlung oberhalb 20 MHz mit dem Netzwerkanalysator messen.
- Temperaturabhängiges ρ\_Cu (bei 300 °C etwa doppelter Widerstand).
- Spulenspannung bei 13,56 MHz rund 0,66 kV Scheitel, bei 40,68 MHz rund 1,46 kV.

## COMSOL: Thermische Ergebnisse

Die Kernaussage: Mit Alu-Unterring und guter Anbindung an die Frontplatte bleibt alles unten unter 50 °C, kritisch ist dann nur noch die Spule. Sie hat außer Strahlung und den SHV-Stiften keinen Wärmepfad, und das Weichlot an den Spulenenden (Sn60Pb40, 183 °C) begrenzt die Leistung auf rund 46 W bei 4 MHz und 78 W bei 13,56 MHz. Im Koppeltest mit PTFE-Platte wird zusätzlich der GFK-Ring oben bindend.

### Wie die Zahlen entstanden sind

| Stand | Lastannahme | Ergebnis | Status |
| --- | --- | --- | --- |
| V6 (30.09.) | 60 W auf Glasinnenwand, Spule 5 A, nur Strahlung | Spule 258–336 °C, Glas 335–460 °C | überholt |
| V7/V8 Sensitivität (07.10.) | 30/60/100 W, Emissionsgrade variiert | GFK-Unterlegring 191–398 °C; Wandleistung dominiert (±70–78 K), Emissionsgrade zusammen unter 30 K | Methode gültig, Zahlen zu hoch |
| V9 (08.10.) | 60 W | Spule max 306 °C, Glas max 432 °C, GFK max 298 °C | überholt |
| V11 adiabat (27.10.) | 60 W, h\_anb 0 | Glas 439, Spule 360, GFK-Ring oben 341, Träger 310 °C | obere Schranke |
| Verankerung (03.11.) | η 0,9, f\_wand 0,22, h\_anb 300, Ist-Zustand | 5 von 5 Beobachtungen getroffen | gültig für den Altaufbau |
| Weg B (04.–06.11.) | 150 W, h\_anb 2000, Alu-Unterring | unten unter 45 °C, Spule 341 °C bei 4 MHz | gültig |
| v13 dünn (26.11.) | 150 W, Frequenzreihe | siehe Tabelle unten | aktueller Stand |

Zwei Validierungen tragen die Thermik: Der Strahlungs-Referenzfall (vier Kugeln) trifft die analytische Lösung auf unter 1 %, und das Modell folgt T ∝ P^¼ auf 1,2 %.

### Verankerung am realen Gerät

Beobachtet am Altaufbau, der mit 40 bis 120 W Spulenleistung lief: Blende nie über 150 °C, Träger unter Last weich geworden, untere O-Ringe (FKM) angegriffen, oberer GFK-Ring unverfärbt, Weichlot an der SHV unberührt. Mit η = 0,9 und f\_wand = 0,22 (also 29,8 % der Spulenleistung als Gesamtlast im Hohlraum) trifft das Modell alle fünf.

Ist-Zustand, Mittel/Maximum in °C, h\_anb 300:

| P\_in | Glas | Spule | Blende | Ring oben | Dichtring | Träger |
| --- | --- | --- | --- | --- | --- | --- |
| 40 W | 131 / 159 | 180 / 185 | 82 / 83 | 85 / 103 | 64 / 92 | 49 / 70 |
| 80 W | 190 / 227 | 253 / 259 | 123 / 124 | 127 / 152 | 95 / 137 | 72 / 104 |
| 120 W | 232 / 275 | 304 / 312 | 154 / 155 | 159 / 188 | 120 / 171 | 91 / 131 |
| 150 W | 258 / 304 | 335 / 343 | 173 / 174 | 179 / 210 | 136 / 192 | 103 / 148 |

Der Altaufbau hält rund 115 W. Gefahren wurde er mit 120 W, und genau die drei Bauteile an dieser Grenze zeigen Spuren. Ein Ersatzmodell T⁴ − T\_amb⁴ = a·P\_wand + b·P\_ohm (Restfehler meist unter 2 K) erlaubt Vorhersagen ohne COMSOL.

### Weg B bei 150 W über der Frequenz (v13 dünn)

Fest: P\_in 150 W, Alu-Unterring, h\_anb 2000 W/(m²K), f\_wand 0,22, 0,02 mbar, h\_shv 296, ohne Zuleitungen und ohne Spulenstäbe. Maxima in °C.

| f \[MHz\] | Spule | Glas | Ring oben | Dichtring | Blende |
| --- | --- | --- | --- | --- | --- |
| 2 | 442,2 | 296,8 | 200,7 | 107,2 | 48,3 |
| 3 | 377,4 | 279,0 | 169,9 | 99,0 | 44,8 |
| 4 | 339,3 | 274,5 | 153,6 | 94,7 | 42,6 |
| 6 | 297,7 | 271,0 | 138,5 | 90,9 | 40,8 |
| 10 | 270,1 | 269,0 | 129,5 | 89,0 | 40,8 |
| 13,56 | 265,2 | 268,4 | 127,3 | 88,6 | 40,6 |
| 27,12 | 273,3 | 268,1 | 128,5 | 88,8 | 40,4 |
| 40,68 | 297,6 | 268,7 | 134,9 | 90,5 | 41,7 |

Die Spule folgt direkt ihrer eigenen Verlustleistung und ist bei 13,56 MHz am kältesten. Das Glas sieht vor allem P\_wand und ändert sich kaum. Energiebilanz bei 4 MHz (test\_15): 47,1 W hinein, 36,1 W über die Anbindung und 10,9 W über Strahlung hinaus.

Zulässige Spulenleistung am Schmelzpunkt des Weichlots (Kriterium T\_max Spule = 183 °C):

| f \[MHz\] | v13 dünn \[W\] | mit Spulenmittel \[W\] | test\_15 \[W\] |
| --- | --- | --- | --- |
| 3 | 35,9 | 38,2 | unter 40 |
| 4 | 46,0 | 48,6 | 45,5 |
| 13,56 | 77,7 | 83,5 | 76,9 |
| 27,12 | 73,5 | 83,0 | 71,1 |
| 40,68 | 63,6 | 74,8 | 60,4 |

Der Wechsel von 4 auf 13,56 MHz verdoppelt die nutzbare Leistung fast. Der Auslegungsfall von 150 W ist mit der jetzigen Lötstelle bei keiner Frequenz erreichbar. Die Zahlen sind eher optimistisch, weil σ\_p über die Leistung konstant gehalten wird.

### Koppeltest: h\_anb-Sweep

Fest: v13 dünn, 13,56 MHz, 0,02 mbar, P\_in 150 W, η\_k 0,9460, P\_met\_ref 3,3691 W, f\_wand 0,22, h\_kont 500, T\_ext 20 °C, Fläche Unterring-Schulter 1056 mm². Max/Mittel in °C.

| Bauteil | h 2000 (Präsentation) | h 280 (Alu-Frontplatte neu, PTFE) | h 140 (Alu wie gezeichnet) | h 25 (alte Edelstahlplatte) |
| --- | --- | --- | --- | --- |
| Spule | 265 / 254 | 281 / 268 | 291 / 278 | 311 / 297 |
| Glas | 268 / 194 | 282 / 221 | 292 / 238 | 309 / 265 |
| GFK-Ring oben | 127 / 109 | 158 / 143 | 182 / 165 | 223 / 200 |
| Dichtring FFKM | 88 / 58 | 133 / 105 | 160 / 134 | 204 / 181 |
| Blende | 40 / 38 | 90 / 88 | 120 / 118 | 169 / 167 |
| Unterring | 36 / 34 | 86 / 84 | 116 / 115 | 166 / 165 |

Mit der neuen Alu-Frontplatte (h ≈ 280) ist der GFK-Ring oben mit 158 °C bindend: über Tg, aber unter der Verfärbungsgrenze von rund 180 °C. Die alte Edelstahlplatte wäre bei 150 W Dauerbetrieb nicht tragfähig. Spule und Glas hängen kaum an h\_anb. Die Zeitkonstante der Aufhängung liegt bei 1 bis 2 h, kurze Tests bleiben darunter.

### Druck (Nachtsweep, korrigiert)

Fest: Weg B, f\_wand 0,22, h\_anb 2000, σ\_vak 0,5, P\_in 150 W. Die Thermik lief im Nachtsweep mit der falschen Plasmalast (η\_k 0,88 statt des echten Werts) und wurde über eine Regression an 136 Punkten nachträglich korrigiert (Fehler Glas 1,2 K, Spule 3,4 K). Nur die `Tkorr_*`-Spalten verwenden.

- Glas 542 bis 546 K und Dichtring höchstens 375 K bei allen Drücken und Frequenzen, sie hängen praktisch nur an P\_in.
- Spule minimal 520 bis 566 K (16 bis 27 MHz, bei 0,01 mbar 10 MHz), maximal 600 bis 622 K bei niedriger Frequenz.
- Bei 4 MHz liefern 14 A bei 0,04/0,07/0,1 mbar nur 82/55/43 W, dort sind 150 W gar nicht erreichbar.

### Was thermisch wirkt und was nicht

| Maßnahme | Wirkung |
| --- | --- |
| GFK-Träger → Alu-Unterring (Weg B) | Blende −69 K, Unterring −57 K, Ring oben −36 K bei 120 W |
| 3 → 6 bis 9 Schrauben zur Frontplatte (h 300 → 2000) | −60 K an der Blende, so viel wie der ganze Werkstoffwechsel |
| Glimmerscheibe unter der Blende | kostet nur 0,19 K |
| Edelstahlgitter statt Alu-Vollblech | Strahlungsleitwert 0,053 → 0,716 ohne Oberflächenbehandlung |
| Macor statt GFK, asymmetrische Emissivität | −13 K bzw. −2 K, wirkungslos im geschlossenen heißen Hohlraum |
| SHV-Stift Messing statt Edelstahl | −26 K an der Spule |
| Kupferrohr 6 × 1 statt Volldraht Ø3 | halbiert R\_Spule (Skintiefe 32,5 µm) |

### Werkstoffgrenzen, die im Modell geprüft werden

Weichlot Sn60Pb40 183 °C, Epoxid-GFK Tg 120 bis 140 °C (Verfärbung ab etwa 180 °C), PEEK Tg 143 °C, FKM etwa 150 °C, FFKM 260 °C, Alu-Abdeckblech 200 °C, Glimmer (Muskovit) etwa 500 °C, Quarzglas etwa 1600 °C.

## Aufhängung Koppeltest

Der aktuelle Entwurf v3 (28.11.) legt die Drehachse der RFN-Drehscheibe senkrecht unter die Blendenmitte. Damit bleibt der Extraktionspunkt beim Schwenken auf ±0,05 mm stehen, und RIT oder RFN müssen nicht mehr nachgestellt werden.

### Aufbau

- Teflonplatte 310 × 460 × 8 als isolierte Basis mit sekundärem Sternpunkt; die PTFE-Platte kann nicht entfallen.
- RIT-Seite: Erhöhung 130 × 210 × 43 mit der bestehenden Triebwerkshalterung. RFN-Seite: Unterteil, Drehscheibe, Frontplatte, RFN. Beide Achsen 158 über der Teflon-Unterseite, Achsabstand rund 255.
- RFN-Blende und RIT-Gitter extrahieren in derselben Ebene (RFN-Gruppe am 28.11. in Inventor nach hinten versetzt). Die Strahlen sollen sich nach etwa 60 cm treffen.

### Entwicklung

| Stand | Änderung |
| --- | --- |
| 17.11., Zeichnungssatz v1 (6 Blätter A3) | Frontplatte Edelstahl mit Stufe 10 auf 6,05; Stift ISO 8734 5×20 im Unterteil (Ø5 H7, Drehscheibe Ø5 E8); Stift 2×10 in der Frontplatte; Zeigerkerben V60° |
| 24./25.11., thermische Prüfung | Edelstahlplatte leitet nur 0,026 W/K, der RFN hängt dort fast adiabat; Passung Ø80 H7/g6 Alu in Edelstahl schließt warm |
| 25.11., Frontplatte v2 | EN AW-6061, Ring Ø124 × 20, Steg 6,05, Hals 65 × 30, Fuß 125 × 10 × 30 mit 4 × Ø3,4; 8 × M2 auf LK Ø84; Leitwert rund 1,6 W/K statt 0,29 |
| 26.11., Blatt 000 v3 | RIT-Halter auf M5 × 70 (Langlöcher nur 6,0 breit); dritte Klemmschraube in B3 |
| 28.11., Drehung analysiert | Mit Drehpunkt am alten Stift wandert die Blende auf einem Kreis R 70,5; Kompensation über Langlöcher reicht nur bis etwa 30° |
| 28.11., v3 Drehpunkt unter Blende | neue Drehscheibe (R120, Bogenlangloch R110 über 110°) und neues Unterteil 170 × 190 mit Skala 0 bis 90° in 5°-Schritten |

### Wärmepfad im Koppeltest

Im Koppeltest gehen bei 150 W rund 30 W (13,56 MHz) bis 37 W (4 MHz) über die Aufhängung. Die Kette Unterring → Frontplatte → Fuß → Drehscheibe → Unterteil → PTFE kommt mit der neuen Alu-Frontplatte auf rund 0,3 W/K; das PTFE ist dann etwa zwei Drittel des Widerstands. Stationär liegt der Unterring bei 150 W dann rund 64 K über Raumtemperatur (COMSOL, h 280), bei rund 100 W entsprechend weniger. Eloxieren ist in der Werkstatt nicht möglich.

Weitere Hebel außerhalb der Frontplatte: mehr Klemmschrauben Drehscheibe/Unterteil, größere Unterteil-Grundfläche (verdoppelt den PTFE-Leitwert), Wärmekapazität für kurze Tests nutzen.

### Offene Punkte an der Aufhängung

- Verschraubung umdrehen: 8 × M2 von vorne mit Senkkopf, damit RFN und Bleche ohne Zirkel demontierbar sind (Vorschlag vom 25.11.).
- M2 A2 in Edelstahl fressen, bei Alu Paste oder Helicoil.
- PTFE-Kaltfluss unter den Schrauben (große Scheiben, nachziehen), PTFE im Plume lädt sich auf.
- Masse von RFN und Blendenbezug auf der schwimmenden PTFE-Platte definiert verbinden.
- Ab etwa 60° steht die neue Drehscheibe hinten über die Teflonkante, vorne bis 75 mm.
- Kabelzug der Koaxleitungen am Deckel abfangen, der RFN hängt mit rund 0,6 kg einseitig.

## Annahmen, Validierung und offene Punkte

Das Modell ist in sich geprüft (Schließprobe 0,034 %, Bilanzprobe 0,058 %, η aus der Feldlösung auf vier bis fünf Stellen). Die größten Unsicherheiten liegen in wenigen angesetzten Größen, nicht in der Numerik.

### Validierungen

| Prüfung | Ergebnis |
| --- | --- |
| L gegen Wheeler/Nagaoka mit Schirmterm (V8) | 0,27 % |
| Gebietskonvergenz 1/R³, drei Paare | R auf 0,047 %, L auf 0,015 % |
| Proximity-Faktor, Richardson-Extrapolation | 2,28 ± 0,05, R folgt √f |
| Strahlungs-Referenzfall vier Kugeln | unter 1 % nach Facettierungskorrektur |
| T ∝ P^¼ (strahlungsbegrenzt) | 1,2 % |
| Spulen-Tischtest in Luft | Verlust innerhalb 30 % der Wärmebilanz |
| Verankerung am Altaufbau | 5 von 5 Beobachtungen mit einem Parametersatz |
| η aus Plasmamessdaten gegen thermische Anpassung | 0,852 gegen 0,9 |
| σ\_vak-Konvergenz | Bilanz < 0,1 % bei 0,5 S/m an allen Frequenzen |
| Druckskalierung am Vollmodell | f\_opt-Verhältnis 4,06 bei Druckverhältnis 4 |

### Angesetzte Größen

| Größe | Wert | Wirkung | Klärung |
| --- | --- | --- | --- |
| f\_wand | 0,22 | vor allem Glas, kaum Spule | OES-Daten, Strahlungsbilanz |
| h\_anb | 2000 (Labor) / 280 (Koppeltest) | alles unten, Spule wenig | zwei Thermoelemente: Klemmring und Unterring-Schulter |
| σ\_p konstant über die Leistung | n\_e, T\_e, T\_g fest | Grenzleistungen eher optimistisch | Langmuir-Daten bei mehreren Leistungen |
| Stoßquerschnitt / ν\_m | 1,18·10⁻¹⁹ m² | verschiebt f\_opt direkt | LXCat zeigt f\_opt Luft 14,5 bis 19 MHz |
| ρ\_Cu temperaturunabhängig | 1,68·10⁻⁸ Ω·m | bei 300 °C rund doppelter Widerstand | iterativ einbauen, dann mf in Studie 2 wieder mitlösen |
| Emissionsgrade | Cu 0,06 bzw. 0,3, Glas 0,9, Mo 0,2, Alu 0,07 | zusammen unter 30 K | unkritisch |
| T\_amb | 293,15 K | – | – |

### Offen im Modell

- [ ] Zuleitungen und Lötstellen als Sweep (Variante C) einbauen, damit die Weichlottemperatur lokal statt über das Spulenmaximum bewertet wird.
- [ ] Spulenstäbe aus Glimmer und Glimmerfüße auf der Lippe als Gebiete ergänzen, Sensitivitäten Stufe 5 rechnen.
- [ ] Stufe 4 der v13-Anleitung mit Bilanzprobe gegen 0,5·V·I\* exportieren.
- [ ] Zwei Impedanzrandbedingungen mit sigma\_st und sigma\_alu statt einer mit sigma\_mo.
- [ ] Imaginärteil der Plasmaleitfähigkeit (ε\_r Plasma) und σ\_p als Ausdruck von f0.
- [ ] Ein EM-Lauf mit elektrisch leitendem Träger bzw. Unterring bei 13,56 MHz.
- [ ] Stufe B/C der Aufhängungs-Thermik: Frontplatte und PTFE als Festkörper, zeitabhängig 0 bis 2 h.
- [ ] Endzahlen für die Arbeit mit relativer Toleranz 0,001 nachrechnen (2 bis 3 K systematisch).
- [ ] Eichfixierung statt σ\_vak als Methodennachweis.

### Offen an der Hardware

- [ ] Verbindung an den Spulenenden: hartlöten, crimpen oder schweißen statt Weichlot, oder einen Wärmepfad für die Spule schaffen.
- [ ] Untere Zuleitung von der Wendel weg führen (0,40 mm zu Windung 2 bis 5).
- [ ] Blendenklemmung ohne PEEK-Kriechen bei 150 W (Keramikschrauben, Torlon/Vespel oder Zuganker).
- [ ] Eigenresonanz der Spule mit dem Netzwerkanalysator messen.
- [ ] Glasfuß-Durchmesser und Glasrohr-AD am realen Gefäß messen (O-Ring-Verpressung, 0,9-mm-Steg).
- [ ] Zugversuch an einer PEEK-Probebuchse, Ofentest 24 bis 48 h bei 175 °C.

### Fragen an die Betreuerin

- Genaue Festfrequenzen der neuen Generatoren (gerechnet mit 13,56, 27,12, 40,68 MHz).
- Nomineller Betriebsdruck, weil das Optimum proportional zum Druck ist.
- Zahlentabelle der Plasmamessungen und ob OES-Daten für eine Strahlungsbilanz existieren.
- Ob 150 W dauerhaft oder gepulst gefahren werden; die Wärmekapazität kauft einige Minuten.

## Quellen: Projektdokumente und Chats

Alle Zahlen oben stammen aus den Projektdokumenten im ABEP-Projekt (Ordner `claude/`) und aus den Chats, die dort nicht vollständig abgelegt sind. Bei Widersprüchen gilt das jüngere Dokument.

| Thema | Projektdokumente |
| --- | --- |
| Anfang und Methodik | `rfn-spule-mph-prompt`, `rfn-coil-teil1.py`, `rfn-spule-stand`, `rfn-praesentation-briefing`, `rfn-index` |
| Geometrie und Netz V7–V10 | `rfn-version7-blende`, `rfn-geometrie-cad`, `rfn-netz-und-gebiet`, `rfn-version9-aufbau`, `rfn-dichtstelle-unten` |
| Löser und EM V10/V11 | `rfn-loeserbefund`, `rfn-loeserbefund-nachtrag`, `rfn-em-ergebnis-v10`, `rfn-em-ergebnis-v11` |
| Thermik V10/V11 | `rfn-thermik-stand-v10`, `rfn-strahlung-referenzfall`, `rfn-thermik-v11-adiabat`, `rfn-thermik-grenzen-und-kontakte` |
| Geometrie v11/v12 | `rfn-geometrie-v11-comsol`, `rfn_parameter_v11.txt`, `rfn-v11-punktlisten`, `rfn-spule-v8-comsol`, `rfn-abdeckung-deckel-v6`, `rfn-unterring-v12`, `rfn-comsol-v12-unterring`, `rfn_parameter_v12.txt` |
| Validierung und Lastfall | `rfn-modellvalidierung-messpunkte`, `rfn-labormodell-massnahmen`, `rfn-thermik-entwurf-v12`, `rfn-uebergabe-aufbau-v12`, `rfn-lastfall-kopplung`, `rfn-verankerung-korrigiert`, `rfn-wegb-und-plasmakopplung`, `rfn-praesentation-zwischenstand-v12` (überholt) |
| Frequenz, Plasma, Druck | `rfn-frequenzvariation`, `rfn-thermik-referenzaufbau-test12`, `rfn-thermik-konvergenz-geloest`, `rfn-sweep41-befund`, `rfn-thermik-frequenzreihe-ergebnis`, `rfn-annahmen-audit`, `rfn-sigma-vak-befund`, `rfn-konvergenz-sigma-vak`, `rfn-plasmaleitfaehigkeit-herleitung`, `rfn-hochdruck-und-neue-plots`, `rfn-sweep-tmax-spule-plan` |
| Präsentation November | `rfn-praesentation-zwischenstand-nov26`, `rfn-briefing-praesentation-nov26` |
| Konstruktion v12–v14 | `rfn-federn-und-peek-auslegung`, `rfn-federn-hoehere-kraft-huelse`, `rfn-zeichnungssatz-v12`, `rfn-staebe-steg-2mm-v13`, `rfn-zeichnungssatz-v13`, `rfn-zeichnungssatz-v14`, `rfn-review-23nov-thermik-hv`, `rfn-blendenklemmung-und-frontplatte` |
| COMSOL v13 | `rfn-geometrie-v13-vs-comsol`, `rfn-comsol-v13-anleitung`, `rfn_parameter_v13*.txt`, `rfn_v13_spulenpfad_kurven.txt`, `rfn-comsol-v13-probelauf-em`, `rfn-v13-duenn-em-lauf`, `rfn-v13-duenn-thermik-ergebnis`, `rfn_parameter_v13_duenn.txt` |
| Koppeltest und Aufhängung | `rfn-frontplatte-waermepfad-koppeltest`, `rfn-koppeltest-waermeabfuhr-mit-ptfe`, `rfn-frontplatte-alu-v2-pruefung`, `rfn-comsol-waermepfad-aufhaengung`, `rfn-hanb-sweep-ergebnis-koppeltest`, `aufhaengung-bewertung-und-zeichnungssatz`, `aufhaengung-zeichnungssatz-v2`, `aufhaengung-drehung-kompensation`, `aufhaengung-v3-drehpunkt-unter-blende` |

Chats mit Inhalten, die nicht oder nur teilweise in den Projektdokumenten stehen:

- [RFN-Aufbau: Drücke und Federn](https://claude.ai/chat/73a0bb87-6d5a-491d-ba16-137192257397) (15.–28.11.): Nachtsweep über 5 Drücke mit Thermikkorrektur, Dateien `rfn_16_*.csv` und `rfn_17_*`
- [COMSOL Simulationsschritte](https://claude.ai/chat/6e54b0d9-afe1-49c9-a6d2-cc99adb8d6b4) (11.11.): Druckvariation 0,01 und 0,04 mbar, Folien abb18–abb20
- [Stoßquerschnitte und LXCat-Daten](https://claude.ai/chat/f7455d00-95f9-4f57-ba2b-a0d9cdd6e698) (07.11.): Maxwell-gemittelte Stoßfrequenzen, `rfn_lxcat_stossquerschnitte_ergebnis.md`
- [plotting](https://claude.ai/chat/1c9db880-11f2-4904-ab84-c47ba86180c3) (07.11.): `rfn_plot_ergebnisse.py`
- [GFK-Ring für Glasdichtung](https://claude.ai/chat/cef88fbc-0cb5-463b-8051-229c61ba7b4f) (16.11.): FEM der Lippe, Freistich
- [Spulenstäbe und GFK-Lippe](https://claude.ai/chat/9dd47cc1-d56d-4cfc-9cf5-2f1b11907145) (23.11.): Stäbe dünn/dick, Git-Wiederherstellung
- [RFN Blendenhalterung Abdichtung](https://claude.ai/chat/6f9327dd-02b1-402a-bd43-0a864978c410) (bis 11.11.): Konstruktion v2 bis v12, Parameter-Excel
- [Zeichnungssatz Isolierbuchse](https://claude.ai/chat/ec859701-5ed7-466a-bb35-a61be1505c0c), [Feder-Baugruppe Zeichnungen anpassen](https://claude.ai/chat/009bca2b-26ec-4ac9-be3c-b2dd6f396e83), [Maßstift-Langloch Bemaßung](https://claude.ai/chat/ab41082e-bd25-4eb9-8f63-1e2ae98b0c44) (15.11.)
- [Halterung RFN Zeichnungssatz](https://claude.ai/chat/213ffa5f-d97c-410b-9e03-12dd91576864) (17.–23.11.): Aufhängung Koppeltest
- [Technical drawings from STP files](https://claude.ai/chat/d765f2c7-527a-4891-8b17-b9620bbea646) (20.10.): RIT10-Halterung im Vakuumtank

Die ersten COMSOL-Schritte im September (Spule\_test\_1 bis 5) sind nur in den Projektnotizen festgehalten; die Chats daraus liegen außerhalb der durchsuchbaren Projektchats.
