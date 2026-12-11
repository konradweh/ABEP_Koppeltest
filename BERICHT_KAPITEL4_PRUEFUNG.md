# Kapitel 4 „Mechanical Design": Belegprüfung

Stand 11.12.2026. Geprüft wurde `chapters/04_mechanical_design.tex`
(708 Zeilen, 6 059 Wörter) gegen `references.bib`. Zeilennummern beziehen
sich auf den Stand vom 28.11.2026.

**Vorweg, weil es beim Lesen auffällt:** Das Kapitel ist fachlich dicht und
gut argumentiert. Die Rechnungen sind nachvollziehbar, die Annahmen meist
benannt, und an mehreren Stellen steht sauber dabei, dass ein Wert
angenommen und nicht gemessen ist. Was fehlt, ist fast durchgehend die
Herkunft der Zahlen, nicht ihre Plausibilität.

---

## 1. Das strukturelle Problem zuerst

```
\section{Requirements}                            Z. 19
\section{Frame}                                   Z. 29
\section{Suspension}                              Z. 69
  \subsection{Heat path through the suspension}   Z. 107
  \subsection{Leak tightness and load path}       Z. 223
  \subsection{Electrical clearances and flashover} Z. 458
  \subsection{Thermal management}                 Z. 566
```

Die Einleitung kündigt an: *„The design of the frame, the suspensions and
the RFN are described in this chapter."* **Einen Abschnitt zum RFN gibt es
aber nicht.** Alles ab Zeile 223 — Dichtheit, Kraftpfad, Federauslegung,
O-Ring, Hochspannung, Wärmehaushalt — handelt vom RFN selbst und hängt als
Unterabschnitt unter *Suspension*.

Das sind **485 der 708 Zeilen, also rund 69 Prozent des Kapitels**, an der
falschen Stelle in der Gliederung.

> **Vorschlag:** `\section{RF neutralizer}` vor Zeile 223 einziehen und die
> vier Unterabschnitte dorthin hängen. *Heat path through the suspension*
> (Z. 107) bleibt bei der Aufhängung, da gehört er hin.

---

## 2. Wo die Literaturarbeit nicht sauber ist

### 2.1 Normen werden benutzt, aber nicht zitiert

Vier Stellen nennen eine Norm im Fließtext und verwenden ihren Inhalt
rechnerisch, ohne `\cite` und ohne Eintrag in `references.bib`:

| Zeile | Norm | Wofür verwendet |
|---|---|---|
| 334 | **DIN EN 13906-1** | Spannungsbeiwert $k=(w+0{,}5)/(w-0{,}75)$ für die Federberechnung |
| 291 | **DIN 7984** | Kopfdurchmesser Ø5,5 mm, begründet die Unterlegscheibe |
| 201 | **ISO-Passung H7/g6** | daraus das Spiel 0,010 bis 0,059 mm |
| 352 | **ISO-Passung H9** | Bohrungstoleranz der O-Ring-Nut |

Das ist der formal deutlichste Mangel. Eine Norm, aus der eine Zahl kommt,
muss zitierfähig im Verzeichnis stehen. DIN EN 13906-1 und DIN 7984 als
eigene Einträge, die Passungen über **ISO 286**.

> Bei DIN EN 13906-1 kommt hinzu: Zeile 339 sagt, die Spannung liege *„well
> below the admissible stress of the wire"*. **Der zulässige Wert wird nie
> genannt.** Ohne ihn ist die Aussage nicht prüfbar. Die Norm liefert ihn —
> er gehört in den Satz oder in die Tabelle.

### 2.2 Acht Datenblätter liegen im Verzeichnis und werden nicht benutzt

`references.bib` enthält bereits Einträge für Glas, Epoxid-GFK, FFKM, PEEK,
Molybdän, PTFE, Glimmer und Al₂O₃ — angelegt am 27.11. für die
Werkstofftabelle in Kapitel 2. Kapitel 4 bewertet genau diese Werkstoffe
gegen genau diese Grenzen:

| Werkstoff | Nennungen in Kap. 4 | Zitate | vorhandener Schlüssel |
|---|---|---|---|
| Glas | 38 | 0 | `schott_duran2026` |
| GFK | 18 | 0 | `matweb_epoxyglass2026` |
| Glimmer | 8 | 0 | `aximmica2026` |
| PEEK | 5 | 0 | `victrex_peek2026` |
| PTFE / Teflon | 8 | 0 | `dupont_teflon2020` |
| FFKM | 2 | 0 | `dupont_kalrez2026` |
| Molybdän | 2 | 0 | `matweb_molybdenum2026` |
| Al₂O₃ | — | 0 | `coorstek_ad962026` |

Konkret betroffen: die PEEK-Glasübergangstemperatur 143 °C (Z. 448) und die
GFK-Glasübergangstemperatur (Z. 611, 698) tragen die gesamte
Kriechargumentation, sind aber unbelegt — obwohl ihre Quelle zwei Kapitel
vorher steht.

**Das ist der billigste Gewinn im ganzen Kapitel.** Die Einträge
existieren, es fehlen nur die `\cite`-Befehle.

### 2.3 Der eine vorhandene Beleg ist in Ordnung

Fußnote in Zeile 40, `moore2009building` — *Building Scientific Apparatus*,
Moore, Davis, Coplan und Greer, Cambridge University Press, 4. Auflage. Das
ist die Standardreferenz für den Bau wissenschaftlicher Apparaturen und für
E-Moduln von Werkstoffklassen angemessen. Die Formulierung
*„Representative values for the material classes specified on the
drawings"* ist korrekt vorsichtig, weil die Zeichnungen nur „Edelstahl" und
„Aluminium" angeben.

Dieselbe Quelle deckt übrigens auch die Vakuumtauglichkeit und das
Ausgasen ab (Abschnitt *Requirements*, Z. 21) — dort steht sie noch nicht.

---

## 3. Wo eine Literaturreferenz hinmuss

Nach Dringlichkeit. Ich nenne das Standardwerk, wo ich sicher bin, dass es
existiert; **Auflage und Jahr musst du prüfen**, die habe ich nicht
verifiziert.

### 3.1 Physikalische Grundlagen, die ohne Quelle dastehen

| Zeile | Inhalt | Art der Quelle |
|---|---|---|
| 474–492 | **Paschen-Gesetz, Townsend-Koeffizient** $\alpha/p = A\exp(-Bp/E)$, $A \approx 9\,$cm⁻¹mbar⁻¹ für N₂, $\gamma \approx 0{,}01$ | Gasentladungsphysik: Raizer, *Gas Discharge Physics*; oder Lieberman & Lichtenberg, *Principles of Plasma Discharges and Materials Processing* |
| 504–510 | **Vakuumdurchschlag, Tripelpunkte, Überschlag entlang Isolatoren** | Hochspannungstechnik; die Aussage „Überschlag entlang eines Isolators tritt bei deutlich kleineren Feldstärken auf" braucht einen Beleg |
| 583, 605, 616 | **Stefan-Boltzmann**, Vierte-Potenz-Mittel, Austauschfaktor $F=(1/\varepsilon_1+1/\varepsilon_2-1)^{-1}$ | Wärmeübertragung: Incropera *Fundamentals of Heat and Mass Transfer*, oder VDI-Wärmeatlas |
| 120–127 | **Reihenschaltung von Leitwerten**, $G = kA/L$, $G = h_cA$ | dieselbe Quelle |
| 416–421 | **Vorspannung** $F_V = M_A/(Kd)$, Anziehfaktor $K \approx 0{,}2$ | VDI 2230 |
| 434–437 | **Scherfläche des Innengewindes** $A_s \approx 0{,}75\pi d L_e$ | Maschinenelemente-Lehrbuch; die Näherung ist nicht selbsterklärend |

Die Paschen-Rechnung ist die am dringendsten belegbedürftige Stelle: Sie
trägt die Betriebsregel *„RF und Bias erst unter 1e-4 mbar einschalten"*,
also eine Sicherheitsanweisung.

### 3.2 Stoffwerte ohne Quelle

| Zeile | Wert | Anmerkung |
|---|---|---|
| 165 | $k \approx 15$ W/(m·K) Edelstahl, $170$ Aluminium | tragen den ganzen Wärmepfadvergleich |
| 207 | $\alpha_\text{Al} = 23\cdot10^{-6}$ K⁻¹ | und implizit $\alpha_\text{St}$ |
| 328 | $G = 71{,}7$ GPa für 1.4310 | daraus $R = 4{,}74$ N/mm |
| 445–447 | PEEK: $E$ 3,6 GPa, Scherfestigkeit 35–50 MPa | Datenblatt liegt vor |
| 618–620 | $\varepsilon$: Cu 0,06, Al blank 0,1, eloxiert 0,8, Glas 0,9 | nirgends belegt, auch nicht in `Ergebnisse/` |
| 652 | $k \approx 0{,}5$ W/(m·K) Glimmer, 0,3 GFK | Datenblätter liegen vor |
| 49 | „roughly a third the density of steel" | stimmt (2,7 zu 7,9), unbelegt |
| 192 | $C \approx 1900$ J/K | aus Massen und spezifischen Wärmen, beide unbelegt |

### 3.3 Erfahrungswerte, die als solche gekennzeichnet gehören

Diese Zahlen sind keine Stoffwerte, sondern Faustwerte. Sie brauchen
entweder eine Quelle oder den ausdrücklichen Vermerk, dass sie geschätzt
sind.

**Vorbildlich gelöst** ist es in Tabelle `tab:suspension-chain` (Z. 135):
*„Contact conductances are assumed values, not measurements."* Genau so.

**Nicht gelöst:**

| Zeile | Wert | Problem |
|---|---|---|
| 630–634 | $h_c$ = 500 / 2000 / 5000 W/(m²K) für trockene Schraubverbindung, Vollkontakt, Indium | hier ohne den Vorbehalt aus Tabelle 4.2, obwohl dieselben Größen |
| 370 | O-Ring-Linienlast 3–6 N/mm, *„a typical range"* | typisch laut wem? |
| 375 | $\mu$ = 0,5–1,0 trocken, 0,05–0,1 geschmiert | trägt die ganze Montageanweisung |
| 355–360 | Verpressung 20–30 % als zulässiges Fenster | **ISO 3601** regelt das, oder das Parker O-Ring Handbook |
| 341 | 1.4310 relaxiert bei 150–210 °C *„by a few percent"* | quantitative Aussage ohne Quelle |
| 412 | $\mu = 0{,}3$ für den Pressverband der Buchse | |

Die O-Ring-Werte sind zugleich der offene Posten **U1** in
`Ergebnisse/BELEGE.md`. Eine Quelle löst beides.

---

## 4. Zwei Zahlen, die untereinander nicht passen

**Spulenspannung.** Kapitel 4 (Z. 466) nennt 650 V RMS bei 13,56 MHz und
daraus 920 V Scheitel. Die `ABEP_Gesamtzusammenfassung.md` schreibt *„rund
0,66 kV Scheitel"*. Entweder verwechselt die Zusammenfassung Effektiv- und
Scheitelwert, oder die Zahlen stammen aus verschiedenen Modellständen.
Zu klären, bevor eine der beiden in den Fließtext geht.

**Federrate.** Kapitel 4 rechnet mit $G = 71{,}7$ GPa und erhält
$R = 4{,}74$ N/mm. Meine Gegenprobe in `Ergebnisse/` nutzte 70 GPa und kam
auf 4,63 N/mm. Der Wert des Berichts ist der genauere; ich habe das in
`BELEGE.md` nachgezogen. Belegt ist allerdings auch er nicht.

---

## 5. Formale Mängel

**Tippfehler**

| Zeile | Ist | Soll |
|---|---|---|
| 101 | „a already existing metal" | „an already existing metal bracket"? Der Satz bricht ab |
| 101 | „height-adjujstment" | „height adjustment" |
| 227 | „the glass vessel is has a seal" | „has a seal" |
| 225 | „aswell" | „as well" |
| 225 | „exept" | „except" |

**Einheitensatz uneinheitlich.** Das Kapitel benutzt sonst durchgehend
`siunitx`, an drei Stellen aber nicht:

- Z. 103: „The front plate is 30 mm thick" → `\SI{30}{\milli\metre}`
- Z. 229: „by 20 \% to 30 \%" → `\SIrange{20}{30}{\percent}`
- Z. 168: `\SI{0.29}{}` — leere Einheit, gibt „0.29" ohne Einheit aus

**Inhaltlicher Prüfpunkt zur Frontplatte.** Zeile 103 sagt, die Frontplatte
sei 30 mm dick. Die spätere Beschreibung (Z. 170) nennt Ring Ø124 mit 20 mm
tiefem Rand und Hals 60 × 30 mm. Die 30 mm sind dort eine Halsabmessung,
nicht die Plattendicke. Der frühe Satz stammt vermutlich noch vom ersten
Entwurf.

---

## 6. Was ich zuerst täte

1. **Die acht vorhandenen Datenblatt-Schlüssel setzen.** Eine Stunde, kein
   Nachschlagen nötig, beseitigt den größten Teil der unbelegten
   Stoffwerte.
2. **Die vier Normen ins Verzeichnis**: DIN EN 13906-1, DIN 7984, ISO 286,
   ISO 3601. Die letzte löst zugleich U1 in `Ergebnisse/BELEGE.md`.
3. **Den zulässigen Spannungswert der Feder nennen**, sonst steht „well
   below" ohne Bezug.
4. **`\section{RF neutralizer}` einziehen.** Rein strukturell, kein
   inhaltlicher Eingriff.
5. **Paschen und Wärmestrahlung belegen** — zwei Lehrbücher decken beides.
6. **Die Spulenspannung klären**, RMS gegen Scheitel.
7. Tippfehler und Einheitensatz.

Punkt 1 bis 3 bringen das Kapitel formal auf Stand. Punkt 5 ist die
eigentliche Literaturarbeit und braucht einen Nachmittag in der Bibliothek.
