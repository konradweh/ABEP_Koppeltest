# Was neu gerechnet werden muss, und was übertragbar bleibt

Stand 28.11.2026. Grundlage sind die Daten dieser Sammlung
(`Spule_test_15`, Geometrie v11), die sieben Projektdokumente in
`00_Modelle_und_Geometrie/Projektdokumente/` und die
`ABEP_Gesamtzusammenfassung.md`.

**Das Leitprinzip für die Einordnung:** Entscheidend ist nicht das Alter
einer Zahl, sondern wovon sie abhängt. Eine Größe, die aus der Gasphysik
oder aus einer geschlossenen Form folgt, überlebt jeden Geometriewechsel.
Eine absolute Temperatur dicht an einer Werkstoffgrenze überlebt ihn nicht.

---

## Was sich zwischen v11 und v13 überhaupt geändert hat

| Änderung | Größe des Effekts |
|---|---|
| Unterring: GFK-Träger und Edelstahlring zu einem Al-6082-Teil | **groß** — Blende −69 K bei 120 W |
| Drei auf sechs bis neun Schrauben zur Frontplatte | **groß** — nochmal −60 K an der Blende |
| Glimmerscheibe 0,15 mm unter der Blende | **vernachlässigbar** — 0,19 K |
| Spule neu gewickelt, `R_maj` 28,6 → 28,67 mm | **klein** — η bei 13,56 MHz 0,9421 → 0,9460 |
| Glimmerstäbe, Steg 0,9 mm, Draht 1,07 mm vom Glas | klein, thermisch noch nicht im Modell |
| GFK-Ring mit Freistich 0,15 ab Ø57 | mechanisch relevant, thermisch klein |

Netto liegt v13 dünn **2 bis 6 K unter** den Zahlen dieser Sammlung. Das
ist der Maßstab: Alles, was von einer Verschiebung dieser Größenordnung
nicht berührt wird, bleibt gültig.

---

## A — Unverändert gültig, unabhängig von der Geometrie

Diese Ergebnisse hängen gar nicht am RFN-Aufbau. Sie müssen nie wieder
gerechnet werden.

### A1 Die Plasmaleitfähigkeit und ihre Skalierung

Reine Gasphysik. `nu_m` = 453,74·p MHz, `sigma_DC` = 3,4604/p S/m,
Drude-Formel für `sigma_p(f, p)`. Hergeleitet aus `n_e`, `T_e`, `T_g` und
dem Stoßquerschnitt — kein Bauteil des RFN kommt darin vor.

Quelle: `Projektdokumente/rfn-plasmaleitfaehigkeit-herleitung.md`.

### A2 `f_opt` proportional zum Druck

Die geschlossene Form

    omega_opt = nu_m · sqrt((2 − alpha) / alpha)

enthält **weder die Elektronendichte noch die Spulengeometrie**. Deshalb
gilt `f_opt ∝ p` unabhängig vom Aufbau. Bestätigt am Vollmodell: das
Verhältnis der Optima bei 0,04 gegen 0,01 mbar ist 4,06 bei einem
Druckverhältnis von 4.

Nur `alpha` ist geometrieabhängig, und das schwach — siehe B4.

### A3 Die LXCat-Analytik

Abbildungen 19 bis 21 beruhen ausschließlich auf Literaturquerschnitten
und einer Maxwell-Mittelung. `f_opt` für Luft 14,5 bis 19 MHz. Kein
Geometriebezug.

### A4 Die Methodik- und Konvergenznachweise

Alles aus `rfn-netz-und-gebiet.md` bleibt gültig, weil es Eigenschaften
des Modellaufbaus beschreibt, nicht des Bauteils:

- Gebietskonvergenz 1/R³ über drei Paare, Produktionseinstellung
  `R_air` 300 mm und `h_vak_max` 40 mm, Restfehler 0,2 % in `L`
- Arbeitsteilung Volumen gegen Impedanzrandbedingung, inklusive der
  Erkenntnis, dass die Oberflächenverluste wegen des Kanteneffekts 17 bis
  22 % zu hoch liegen
- die Netzregeln und die Löserbefunde, `sigma_vak` = 0,5 S/m
- Strahlungs-Referenzfall unter 1 %, T ∝ P^¼ auf 1,2 %

Diese Abschnitte tragen den Validierungsteil der Arbeit und müssen nicht
angefasst werden.

---

## B — Übertragbar, aber mit Vorbehalt

Qualitativ und in der Rangfolge belastbar. Für Absolutwerte nahe einer
Grenze nachrechnen.

### B1 Die Form der Frequenzkurven und die Frequenzempfehlung

**Das ist das Hauptergebnis der Arbeit, und es ist robust.** Das Audit
nennt den Kopplungsgrad die am besten abgesicherte Größe: `eta` ist
stromunabhängig, weil sich der Strom herauskürzt, und aus der Feldlösung
auf vier bis fünf Stellen bestätigt.

Die Empfehlung — Optimum um 15 MHz, von den Festfrequenzen ist 13,56 MHz
die beste, Abstand zu 27,12 MHz klein, zu 2 MHz groß — ist in v13 bestätigt
worden, nicht widerlegt. Das Spulenminimum liegt in beiden Ständen bei
13,56 MHz.

Mitnehmen: ja. Mit v13-Zahlen zitieren, wenn vorhanden.

### B2 Die thermische Wirkungstabelle

Welche Maßnahme wieviel bringt, ist eine Rangfolge und bleibt gültig:
Alu-Unterring −69 K, mehr Schrauben −60 K, Messing statt Edelstahl am
SHV-Stift −26 K, Kupferrohr halbiert den Spulenwiderstand, Glimmerscheibe
0,19 K, innere Strahlungsmaßnahmen wirkungslos.

### B3 Die Betriebskarten und die Druckabhängigkeit

Abbildungen 13, 15, 16 bis 18. Die Struktur stimmt: wo es kühl bleibt, wo
die Stromgrenze beißt, wie das Optimum mit dem Druck wandert. Für
Absolutwerte gilt der 2-bis-6-K-Abzug, und es kommen zwei eigene Vorbehalte
dazu — siehe C3 und C5.

### B4 Der Skineffekt-Exponent 0,465

Hängt an der Spulengeometrie, und die hat sich nur minimal geändert
(`R_maj` 28,6 → 28,67, 5,9 → 5,911 Windungen). Der Exponent dürfte
innerhalb seiner eigenen Unsicherheit gleich bleiben. Mitnehmen, bei
Gelegenheit aus den v13-Daten nachprüfen — das Plotskript gibt ihn beim
Lauf auf der Konsole aus.

### B5 Proximity-Faktor und Induktivität

2,28 ± 0,05 aus der Richardson-Extrapolation. `L` fällt von 1,488 auf
1,338 µH; v13 dünn gibt 1,4245 µH bei 13,56 MHz, also dieselbe
Größenordnung. Für die Generatoranpassung sollte der v13-Wert verwendet
werden, für die Diskussion des Proximity-Effekts reicht der alte.

---

## C — Muss neu gerechnet werden

Nach Dringlichkeit.

### C1 Der Koppeltest-Betriebsfall ⚠ am dringendsten

**Warum:** Mit der neuen Alu-Frontplatte liegt `h_anb` bei rund 280 statt
2000 W/(m²K). Damit ist nicht mehr die Spule bindend, sondern der
**GFK-Ring oben mit 158 °C** — über seiner Glasübergangstemperatur von 120
bis 140 °C und dicht an der Verfärbungsgrenze von etwa 180 °C.

Alle Thermikzahlen dieser Sammlung sind mit `h_anb` = 2000 gerechnet, also
für den Laborfall. **Für den Koppeltest gelten sie nicht.**

Der `h_anb`-Sweep (`Spule_test_21`) existiert bereits, liegt hier aber
nicht als Datensatz vor. Erster Schritt wäre, ihn zu holen statt ihn neu zu
rechnen.

Offen bleibt auch dann: Stufe B/C der Aufhängungsthermik mit Frontplatte
und PTFE als Festkörper, zeitabhängig über 0 bis 2 Stunden. Die
Zeitkonstante liegt bei 1 bis 2 h — kurze Tests bleiben darunter, und das
ist für die Versuchsplanung entscheidend.

### C2 Der Imaginärteil der Plasmaleitfähigkeit ⚠ betrifft die Kernaussage

**Warum:** Oberhalb von etwa 9 MHz ist der Imaginärteil größer als der
Realteil, bei 40,68 MHz um Faktor 4,5. Trägt das Plasmagebiet nur eine
reelle Leitfähigkeit bei εᵣ = 1, fehlt er vollständig. Die Eindringtiefe
wäre dann 27,7 mm statt 9,0 mm bei 40,68 MHz.

Das betrifft **genau den Bereich, in dem das Optimum liegt** — also die
Hauptaussage der Arbeit. Die Richtung der Korrektur lässt sich ohne
Rechnung nicht angeben.

Erster Schritt kostet nichts: nachsehen, welche relative Permittivität das
Plasmagebiet im Modell trägt. Steht dort 1, muss gerechnet werden.

### C3 `sigma_p` über die Leistung

**Warum:** Im ganzen Sweep ist `n_e` über 40 bis 150 W festgehalten. Real
wächst die Elektronendichte mit der absorbierten Leistung. Bei kleiner
Leistung ist `Re sigma_p` also zu groß angesetzt, der nötige Strom real
größer und die Spule heißer als gerechnet.

Das Audit nennt das die **schwerwiegendste offene Annahme**. Betroffen sind
alle Grenzleistungen und alle Betriebskarten — also genau die Aussagen, die
in einen Betriebsparameter übersetzen.

Die Frequenzreihe bei festen 150 W ist davon kaum betroffen.

Braucht Langmuir-Daten bei mehreren Leistungen, also erst eine Frage an die
Betreuerin.

### C4 Der Vergleich Edelstahl gegen Aluminium

**Warum:** Er ist nie sauber gerechnet worden. Das Modell war elektrisch
durchgängig Aluminium; die „Ist-Zustand"-Zeilen sind dieselbe Elektrik mit
zu kleinem Strom. Die separate EM-Reihe stammt aus einem früheren
Modellzustand und wurde nie nachgerechnet.

**Die Frage ist, ob dieser Vergleich überhaupt noch gebraucht wird.** Die
Gesamtzusammenfassung sagt: *„Die Ist-Zustand-Reihe mit Edelstahlring ist
in der aktuellen Datei nicht bestätigt und entfällt, weil Aluminium gebaut
wird."*

- Dient er nur der **Begründung der Werkstoffwahl**, reicht das Argument
  aus der Verlustaufteilung: der Ring trägt 30 % des Metallverlusts bei
  4 MHz und 45 % bei 40,68 MHz, und Aluminium senkt den Metallverlust um
  15 bis 32 %. Dafür braucht es keinen neuen Lauf.
- Soll er als **Vorher-Nachher** in die Arbeit, muss er einmal richtig
  laufen: Leitfähigkeit des Unterrings als eigene Sweepzeile, danach
  entscheidet die Schließprobe in einem einzigen Lauf.

Abbildungen 01 bis 05 hängen daran. Vorher klären, wofür sie gebraucht
werden.

### C5 Die Druckabhängigkeit, sauber aus einer Quelle

**Warum:** Zwei Mängel überlagern sich. Erstens ist der Nachtsweep
thermisch per Regression korrigiert, nicht direkt gerechnet. Zweitens
mischen die Abbildungen 16 bis 18 zwei Datenstände — die 0,02-mbar-Marke
steht auf 17,2 MHz aus der alten EM-Reihe, während die Druckdaten 16 MHz
geben.

Dazu ist `sigma_p` bei 0,01 und 0,1 mbar nur hochgerechnet, nicht
gerechnet.

Ein v13-Drucklauf **mit korrektem `eta_k` in der Thermik** würde alle drei
Punkte auf einmal erledigen. Die Lehre aus dem Nachtsweep steht in Befund
A1: prüfen, ob die Thermiklast aus dem EM-Ergebnis kommt.

### C6 Das Abbruchkriterium für die Spule

**Warum:** Die Grenzleistungen beruhen auf 183 °C, dem Schmelzpunkt von
Weichlot Sn60Pb40. Ob dieses Kriterium noch gilt, ist **offen** — der
Plotter-Quelltext behauptet die Hartlötung als erledigt, die
Gesamtzusammenfassung vom 28.11. führt sie als offenen Hardwarepunkt, und
die v13-Ergebnisse vom 26.11. rechnen weiterhin dagegen. Siehe Befund C3.

Solange das nicht entschieden ist, steht die wichtigste Betriebszahl der
Arbeit auf einem Kriterium, von dem niemand sagen kann, ob es noch
zutrifft.

Die Zusammenfassung nennt die Richtung: *„Zuleitungen und Lötstellen als
Sweep (Variante C) einbauen, damit die Weichlottemperatur lokal statt über
das Spulenmaximum bewertet wird."* Solange das Maximum über die ganze Spule
genommen wird, ist jede Grenzleistung konservativ, aber am falschen Ort
gemessen.

---

## D — Billige Prüfungen, die viel klären

Kein Rechenlauf nötig oder nur ein kurzer.

| Prüfung | Aufwand | Klärt |
|---|---|---|
| Permittivität des Plasmagebiets im Modell nachsehen | Minuten | ob C2 ein Problem ist |
| Volumenintegral `mf.Qrh` über die Vakuumgebiete | eine Auswertung ohne Lauf | ob `sigma_vak` Leistung umsetzt, die die Bilanz nicht sieht |
| Glasdurchmesser am realen Gefäß messen | Messschieber | ob die O-Ring-Pressung im Fenster bleibt (siehe Ordner 06) |
| Zwei Thermoelemente, Klemmring und Unterring-Schulter | ein Versuch | `h_anb`, die größte Einzelunsicherheit |
| Eigenresonanz mit dem Netzwerkanalysator | ein Versuch | ob Empfehlungen über 20 MHz überhaupt tragen (geschätzt 29 bis 41 MHz) |
| Skineffekt-Exponent aus den v13-Daten ablesen | Skriptlauf | B4 |

---

## Kurzfassung

**Nicht anfassen:** Plasmaherleitung, `f_opt ∝ p`, LXCat, alle
Konvergenz- und Validierungsnachweise.

**Mitnehmen, Modellstand dazuschreiben:** Frequenzempfehlung 13,56 MHz,
Wirkungstabelle, Betriebskarten, Proximity-Effekt.

**Neu rechnen, in dieser Reihenfolge:** Koppeltest mit `h_anb` ≈ 280 (C1),
Plasma-Permittivität prüfen (C2), Druckreihe sauber auf v13 (C5),
Spulenkriterium neu definieren (C6). `sigma_p` über die Leistung (C3)
braucht erst Messdaten; der Edelstahlvergleich (C4) nur, wenn er wirklich
in die Arbeit soll.
