# Kapitel 5 „Thermal and Current Simulation": Belegprüfung

Stand 11.12.2026. Geprüft wurde `chapters/05_thermal_simulation.tex`
(891 Zeilen, 6 079 Wörter, **null `\cite`**) gegen `references.bib`.

**Vorweg:** Die Abschnitte *Model Validation* (Z. 786) und *Open
Uncertainties* (Z. 857) sind das Beste im ganzen Bericht. Sie nennen
Schließprobe, Netzkonvergenz, Proximity-Faktor, den Bankversuch und die
Verankerung am alten RFN, und sie sagen ausdrücklich, was nicht passt —
etwa dass der untere GFK-Träger beschädigt war, während das Modell den
oberen Ring wärmer vorhersagt. Diese Selbstkritik ist wissenschaftlich
genau richtig und sollte nicht beim Überarbeiten verlorengehen.

Die Mängel liegen woanders.

---

## 1. Dem Kapitel fehlen alle Abbildungen

```
begin{figure}-Umgebungen in Kapitel 5:   0
Bilddateien in pic/05_thermal_simulation/: 11
```

Elf fertige Abbildungen liegen bereit — `abb01_kopplungsgrad` bis
`abb08_leistungsleiter` sowie `abb_A` bis `abb_C` — und **keine einzige ist
eingebunden**. Ein Ergebniskapitel von 6 000 Wörtern über Kurvenverläufe,
Optima und Temperaturverteilungen besteht derzeit nur aus Text und Tabellen.

Die Ursache steht im Kopf der Datei (Z. 1–7):

> `% Chapter 5, rewritten as running text with the calculations behind it.`
> `% Replaces the current bullet-point version completely.`
> `% Figures: the figure environments of your current version are kept as`
> `% placeholders below. Put your own \includegraphics lines back in.`

Die Platzhalter sind beim Umschreiben verlorengegangen. **Dieser
Arbeitskommentar muss vor der Abgabe ohnehin raus**, aber erst, wenn die
Abbildungen wieder drin sind.

Zuordnung der vorhandenen Dateien zu den Abschnitten:

| Bilddatei | gehört zu Abschnitt |
|---|---|
| `abb01_kopplungsgrad` | *Coupling degree and ohmic loss versus frequency* (Z. 451) |
| `abb02_restverlust` | ebenda |
| `abb03_spulenstrom` | *Power chain and coil current* (Z. 296) |
| `abb04_induktivitaet` | *Model Validation*, Induktivität (Z. 803) |
| `abb05_verlustaufteilung` | *Loss distribution among components* (Z. 625) |
| `abb06_temperaturen` | *Thermal verification at 4 MHz* (Z. 695) |
| `abb07_energiebilanz` | ebenda |
| `abb08_leistungsleiter` | *Thermal design variants* (Z. 652) |
| `abb_A_querschnitte` | *Collision frequency from LXCat* (Z. 254) |
| `abb_B_optimum_kurve` | *Recommendation sensitivity* (Z. 575) |
| `abb_C_fopt_datensaetze` | ebenda |

> Zu jeder dieser Abbildungen liegt in
> `Ergebnisse/` ein Beiblatt mit Achsen, festgehaltenen Parametern und
> Einschränkungen — brauchbar als Rohstoff für die Bildunterschriften.
> Die Nummern dort sind andere, die Zuordnung steht in
> `Ergebnisse/README.md`.

---

## 2. Ein Werkstoffwiderspruch, der zwei Argumente berührt

Drei Stellen nennen drei verschiedene Dinge für dasselbe Bauteil:

| Fundstelle | Werkstoff | Grenze |
|---|---|---|
| Kapitel 2, Werkstofftabelle (Z. 79) | **Borosilikat**, DURAN 3.3, zitiert `schott_duran2026` | $T_g$ 525 °C |
| Kapitel 5 (Z. 342) | **Quarz** („Quartz is transparent from about 200 nm") | — |
| COMSOL-Modell, Gebiet 6 | **Quarz** | — |
| `ABEP_Gesamtzusammenfassung.md` | **Quarzglas** | etwa 1600 °C |

Das ist nicht nur ein Namensproblem, es trägt zwei Argumente:

**Thermisch.** Das Glas erreicht in den Ergebnissen 265 bis 295 °C. Gegen
Borosilikat-$T_g$ von 525 °C ist das eine Marge von gut 230 K, gegen Quarz
mit rund 1600 °C eine triviale. Die Schlussfolgerung kippt nicht, aber die
genannte Marge wäre um ein Vielfaches falsch.

**Optisch, und das wiegt schwerer.** Die Begründung für
$f_\text{wall}=0{,}22$ in Zeile 341–345 lautet sinngemäß: Quarz ist ab
200 nm transparent, Stickstoff strahlt stark im zweiten positiven System
zwischen 300 und 400 nm, also verlässt ein großer Teil der Leistung das
Gefäß als Licht. **Borosilikat transmittiert aber erst ab etwa 300 nm** und
schneidet damit genau in dieses Band hinein. Ist das Gefäß wirklich DURAN,
wird die optische Abfuhr kleiner und $f_\text{wall}$ größer als
angenommen — und $f_\text{wall}$ ist laut Annahmen-Audit ohnehin einer der
größten offenen Posten.

> **Zu klären, bevor irgendetwas davon zitiert wird:** Aus welchem Glas ist
> das Entladungsgefäß tatsächlich? Danach Modellmaterial, Werkstofftabelle
> und das optische Argument in Übereinstimmung bringen.

---

## 3. Die Grundlage des Plasmamodells ist unbelegt

Zeile 190–193:

> *The plasma parameters come from measurements on the RFN in nitrogen at
> 0.02 mbar: $n_e \approx 3{,}5\cdot10^{17}$ m⁻³,
> $T_e \approx 4{,}5$ eV und $T_g \approx 430$ K. **They were read off
> figures, a table of the values is still outstanding.***

Auf diesen drei Zahlen ruht die gesamte Kette: $\nu_m$, daraus alle acht
$\sigma_p$, daraus jeder Kopplungsgrad, daraus jeder Strom und jede
Temperatur. Das Kapitel sagt das selbst eine Seite später — *„All eight
conductivities of the frequency series thus rest on a single uncertain
number"*.

Die Messung hat **keine Quellenangabe**: weder wer sie durchgeführt hat,
noch wann, noch wo die Figuren stehen, von denen abgelesen wurde. Das ist
die mit Abstand wichtigste fehlende Referenz des Kapitels.

Die Ehrlichkeit des Satzes ist gut. Als Beleg reicht sie nicht — eine
Messung braucht Urheber und Fundstelle, auch wenn sie institutsintern ist.
Auf der Fragenliste an die Betreuerin steht die Zahlentabelle bereits.

---

## 4. Namentlich genannte Quellen ohne Zitat

Dasselbe Muster wie in Kapitel 4: Eine Quelle wird beim Namen genannt und
quantitativ verwendet, steht aber nicht im Verzeichnis.

| Zeile | Genannt | Verwendet für |
|---|---|---|
| 259 | **LXCat**, acht Datenbanken (Biagi, IAA, IST-Lisbon, Itikawa, Morgan, MuroranIT, SIGLO, TRINITI) | alle Stoßquerschnitte, der ganze Abschnitt 5.1.4 |
| 265 | **BOLSIG+** | Definition des effektiven Querschnitts |
| 28 | **COMSOL Multiphysics 6.2** (elfmal im Kapitel) | das Werkzeug der gesamten Arbeit |
| 167 | **Drude-Modell** | die Plasmaleitfähigkeit |
| 824 | **Churchill–Chu** | Wärmebilanz des Bankversuchs, freie Konvektion am Draht |
| 800 | **Richardson-Extrapolation** | Restfehlerabschätzung des Netzes |

Die LXCat-Zitate sind wieder keine Stilfrage: Der Exportkopf in
`Ergebnisse/05_Analytik_Stossfrequenz_und_Optimum/Tabellen/lxcat_querschnitte_n2_o2_rohexport.txt`
schreibt das Format wörtlich vor und verlangt jede Datenbank einzeln, mit
Abrufdatum 7. November 2026.

Churchill–Chu ist der direkte Gegenpart zu DIN EN 13906-1 in Kapitel 4:
eine benannte Korrelation, deren Zahlenergebnis in eine Validierungsaussage
eingeht.

---

## 5. Physikalische Grundlagen ohne Quelle

| Zeile | Inhalt | Art der Quelle |
|---|---|---|
| 57 | **A-Formulierung** $\nabla\times(\mu^{-1}\nabla\times A) + (j\omega\sigma-\omega^2\varepsilon)A = J_e$ | Lehrbuch der numerischen Elektrodynamik, oder die COMSOL-Dokumentation |
| 68 | **Skintiefe** $\delta=\sqrt{2/(\omega\mu_0\sigma)}$ | Standardlehrbuch |
| 167–180 | **Drude-Leitfähigkeit** und ihr Realteil | Lieberman & Lichtenberg, *Principles of Plasma Discharges and Materials Processing*; oder Raizer |
| 184–188 | $n_g=p/(k_BT_g)$, $\bar v_e$, $\nu_m=n_g\sigma_m\bar v_e$ | dieselbe Quelle |
| 356–358 | **Strahlungsaustausch**, Radiosität $J=\varepsilon\sigma T^4+(1-\varepsilon)G$ | Incropera, oder VDI-Wärmeatlas |
| 371 | **Konzentrische Kugeln**, Formel des Referenzfalls | dieselbe Quelle |
| 344 | **Zweites positives System des Stickstoffs**, 300 bis 400 nm | Plasmaspektroskopie; trägt das $f_\text{wall}$-Argument |
| 810 | **Einzeldraht-Wechselstromwiderstand** $R_{ac}=\rho l/(2\pi a\delta)$ | Standardlehrbuch |
| 875–878 | Temperaturgang von $\rho_\text{Cu}$, Faktor 1,9 bei 250 °C, $\alpha\approx0{,}47$ | Stoffdatensammlung |

Angaben zu Auflage und Jahr habe ich bei keinem dieser Werke geprüft.

---

## 6. Stoffwerte ohne Quelle

| Zeile | Wert |
|---|---|
| 94–99 | $\sigma$: Cu 5,96e7, Al 2,5e7, **Mo 1,87e7**, Edelstahl 1,4e6 S/m — für Molybdän liegt `matweb_molybdenum2026` bereits im Verzeichnis |
| 840 | Anlaufen von Epoxidlaminat: Gelbfärbung ab 180 °C, Braunfärbung ab 220 °C — trägt die Verankerung am alten RFN, `matweb_epoxyglass2026` liegt vor |
| 849 | FKM-Grenze „much lower" als FFKM — unbeziffert und unbelegt, für FFKM liegt `dupont_kalrez2026` vor |
| diverse | Emissionsgrade, dieselben wie in Kapitel 4 unbelegt |

---

## 7. Was sehr gut ist und bleiben sollte

- **Die Schließprobe läuft automatisch auf jeder Sweepzeile** (Z. 793).
  Das ist vorbildliche Praxis und gehört genau so in den Methodenteil.
- **Die drei Löserbefunde** (Z. 383 ff., 429 ff.): inaktiver
  Strahlungskopplungsknoten, Diffusfläche mit fester Temperatur, und die
  verschachtelte parametrische Lösung mit Faktor 29. Fehler zu
  veröffentlichen, die man gemacht hat, ist selten und wertvoll.
- **Der Satz „A case is only a case if all its parameters stand in the same
  row"** (Z. 441) — dieselbe Regel steht als Arbeitsregel in `CLAUDE.md`.
- **Der Widerspruch am alten RFN** (Z. 843 ff.), der offen benannt und mit
  zwei möglichen Erklärungen versehen wird, statt ihn zu glätten.

---

## 8. Reihenfolge

1. **Die elf Abbildungen einbinden.** Ohne sie ist das Kapitel unvollständig,
   und die Bilder liegen fertig da.
2. **Die Glasfrage klären** — Quarz oder Borosilikat. Betrifft Marge und
   $f_\text{wall}$.
3. **Die Plasmamessung belegen.** Urheber, Datum, Fundstelle. Die
   Zahlentabelle steht ohnehin auf der Fragenliste.
4. **LXCat-Zitate**, neun Einträge, Wortlaut liegt fertig vor.
5. **Die vier vorhandenen Datenblatt-Schlüssel setzen** (Mo, GFK, FFKM, Glas).
6. **COMSOL, Drude, Churchill–Chu, Richardson, BOLSIG+** ins Verzeichnis.
7. Lehrbuchphysik belegen — zwei bis drei Werke decken Abschnitt 5 ab.
8. **Den Arbeitskommentar Z. 1–7 löschen**, zuletzt.
