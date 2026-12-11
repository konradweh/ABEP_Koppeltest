# Spezialisierungsmodul-Bericht: Kapitelprüfung

Stand 07.12.2026. Geprüft wurde `C:\Users\kw\Documents\Spezialisierungsmodul\`,
alle neun eingebundenen Dateien aus `chapters/` plus `references.bib`.

Dieses Dokument liegt im Repo, der Bericht selbst nicht. Es ersetzt keine
inhaltliche Fachprüfung — geprüft ist, was sich am Text selbst feststellen
lässt: Umfang, Zitierdichte, vorhandene Arbeitsnotizen, und welche namentlich
genannten Quellen noch keinen Beleg haben.

---

## Gesamtbild

| Kapitel | Wörter | `\cite` | TODO | Zustand |
|---|---|---|---|---|
| `abstract` | 17 | 0 | 1 | Stummel |
| `01_introduction` | 234 | **4** | 1 | Anfang steht, bricht ab |
| `02_fundamentals` | 965 | **9** | 5 | teils geschrieben, am besten belegt |
| `03_related_work` | 59 | 0 | 1 | Stummel |
| `04_mechanical_design` | **6 059** | **1** | 0 | ausgeschrieben, **praktisch unbelegt** |
| `05_thermal_simulation` | **6 079** | **0** | 1 | ausgeschrieben, **vollständig unbelegt** |
| `06_discussion` | 76 | 0 | 1 | Stummel |
| `07_conclusion` | 66 | 0 | 1 | Stummel |
| `appendix_a` | 20 | 0 | 1 | Stummel |

**Der eine Befund, der alles andere überwiegt:** Kapitel 4 und 5 sind
zusammen rund 12 100 Wörter, also etwa 85 Prozent des geschriebenen Texts,
und tragen zusammen **eine einzige Literaturstelle**. Das ist die Substanz
der Arbeit, und sie steht derzeit ohne Beleg da.

Die Stummel sind dagegen unkritisch — sie sind als solche erkennbar und
tragen brauchbare Notizen.

---

## Deine zweite Frage: ja, die Kommentare sind da

**In allen fünf Stummeln steht schon ein ausformulierter TODO-Kommentar**,
und sie sind besser als übliche Platzhalter. Der zu Kapitel 6 ist faktisch
eine Gliederung:

> vergleiche die simulierten Spitzentemperaturen gegen die
> Werkstoffgrenzen für Viton und GFK, nenne die Marge, diskutiere welche
> vereinfachenden Annahmen (Geometrievereinfachung, Kontaktwiderstand,
> stationär statt transient) sie verschieben könnten, und was das im
> Betrieb heißt (Einschaltdauer, ob das Design geändert werden muss)

Das lässt sich direkt in Fließtext überführen, und alle vier Bausteine
liegen vor: Spitzentemperaturen in `Ergebnisse/`, Werkstoffgrenzen in
Kapitel 2, die Annahmen in `BEFUNDE_UND_OFFENE_PUNKTE.md` (A5 bis A8) und
die Betriebsfolgen in `WAS_NEU_RECHNEN.md`.

Ebenso brauchbar:

- **Kapitel 3** enthält bereits die Entscheidungshilfe mit: *„wenn es nicht
  viel zu sagen gibt, schlage das Kapitel zu Kapitel 2 statt es dünn zu
  lassen"*. Das halte ich für die richtige Wahl — in der ganzen
  Dokumentation ist mir keine vergleichbare Vorarbeit begegnet, auf die
  sich ein eigenes Kapitel stützen ließe.
- **Kapitel 7** nennt den Koppeltest als experimentelle Validierung und den
  Anschluss an die Masterarbeit.
- **Kapitel 2** hat fünf TODOs, zwei davon sind konkrete Prüfaufträge: die
  Lotlegierung muss zu dem passen, was tatsächlich verbaut wird, und die
  Legierung des Edelstahlrings ist zu bestätigen.

**Wo keine Kommentare stehen:** in Kapitel 4 (gar keine) und in Kapitel 5
(einer). Das sind genau die ausgeschriebenen Kapitel — dort fehlen nicht
Notizen, sondern Belege.

---

## Kapitel für Kapitel

### `abstract` — Stummel
Zuletzt schreiben. Die Kernzahlen stehen fest: Optimum um 15 MHz, von den
Festfrequenzen 13,56 MHz, Grenzleistung 46 W bei 4 MHz gegen 78 W bei
13,56 MHz.

### `01_introduction` — gut angefangen, bricht ab
Vier Zitate auf 234 Wörter, sauber aufgebaut von der elektrischen Antriebs-
technik über ABEP zum Projekt. Der TODO sagt, was fehlt: die Verengung auf
das konkrete Problem dieses Spezialisierungsprojekts.

### `02_fundamentals` — das am besten belegte Kapitel
Neun Zitate, davon acht Datenblätter für die Werkstoffgrenzen. Die beiden
Prüf-TODOs sollten vor der Abgabe erledigt sein, weil die
Werkstoffgrenzentabelle in Kapitel 6 die Bezugsgröße für jede Margenaussage
ist.

> **Diese Tabelle ist zugleich die Quelle für die Werkstoffgrenzen in
> `Ergebnisse/`.** Dort sind sie als unbelegt geführt (`BELEGE.md`, U2) und
> verweisen hierher, nicht umgekehrt.

### `03_related_work` — zusammenlegen
Siehe oben. Als eigenes Kapitel mit 59 Wörtern fällt es negativ auf.

### `04_mechanical_design` — ausgeschrieben, unbelegt

> **Im Detail geprüft** in [`BERICHT_KAPITEL4_PRUEFUNG.md`](BERICHT_KAPITEL4_PRUEFUNG.md):
> Belegstellen mit Zeilennummern, vier benutzte aber nicht zitierte Normen,
> acht ungenutzte Datenblatt-Einträge und ein Strukturproblem.
6 059 Wörter über Rahmen, Aufhängung, Wärmepfad, Dichtheit, elektrische
Abstände und Wärmemanagement. Eine Fußnote mit Elastizitätsmoduln ist die
einzige Literaturstelle.

Keine TODOs. Was fehlt, ist nicht Text, sondern Herkunft.

### `05_thermal_simulation` — ausgeschrieben, null Belege
6 079 Wörter, **kein einziges `\cite`**. Das Kapitel nennt dabei namentlich:
acht LXCat-Datenbanken, BOLSIG+, COMSOL (elfmal), das Drude-Modell, eine
Maxwell-Mittelung. Alle ohne Beleg.

Ein `\todo{brazing alloy, solidus}` steht in Zeile 725 — der hängt an
derselben offenen Frage wie Befund C3 in `Ergebnisse/`: ob die Spulenenden
hart- oder weichgelötet werden. **Das ist nicht nur eine Fußnote, sondern
die Grundlage der Grenzleistungsaussage.**

### `06_discussion`, `07_conclusion`, `appendix_a` — Stummel mit guter Notiz
Siehe oben.

---

## Referenzvorschläge

Gegliedert nach Dringlichkeit. Ich nenne, **was** belegt werden muss und
**welche Art Quelle** passt. Wo ich eine konkrete Arbeit kenne, steht sie
dabei; wo nicht, steht das ausdrücklich. Bibliographische Angaben, die ich
nicht geprüft habe, habe ich nicht erfunden — die musst du selbst
nachschlagen.

### Zwingend, weil die Quelle es verlangt

**LXCat und seine acht Datenbanken.** Kapitel 5 nennt Biagi, IAA,
IST-Lisbon, Itikawa, Morgan, MuroranIT, SIGLO und TRINITI beim Namen. Der
Exportkopf in
`Ergebnisse/05_Analytik_Stossfrequenz_und_Optimum/Tabellen/lxcat_querschnitte_n2_o2_rohexport.txt`
schreibt wörtlich das Zitierformat vor und verlangt **jede Datenbank
einzeln**, mit Abrufdatum 7. November 2026. Dazu die Plattform selbst
(www.lxcat.net).

Das sind neun Einträge, und sie sind keine Kür: LXCat macht die Nennung zur
Bedingung der Nutzung. Der Wortlaut steht in der Datei.

**BOLSIG+** wird in Kapitel 5 als Lösertyp genannt und braucht seine
Originalveröffentlichung.

### Hoch, weil namentlich genannt und tragend

| Was | Wofür | Hinweis |
|---|---|---|
| **COMSOL Multiphysics 6.2** | elfmal genannt, das Werkzeug der ganzen Arbeit | Software-Zitat mit Version |
| **Drude-Modell** | Grundlage der Plasmaleitfähigkeit, Kapitel 5 | Lehrbuch der Plasmaphysik; die Herleitung steht in `Projektdokumente/rfn-plasmaleitfaehigkeit-herleitung.md`, aber die stützt sich selbst auf kein Zitat |
| **Wheeler- und Nagaoka-Näherung** | Vergleichswerte der Induktivität (2,03 bzw. 2,039 µH) | beides klassische Arbeiten zur Spuleninduktivität; genaue Angaben bitte nachschlagen, ich habe sie nicht geprüft |
| **Richardson-Extrapolation** | Proximity-Faktor 2,28 ± 0,05 | Standardverfahren der Numerik, braucht eine Referenz |
| **ISO 3601** | O-Ring-Nuten und Verpressung | der Index nennt sie bereits für die alte Dichtstelle; löst zugleich U1 in `Ergebnisse/BELEGE.md` |

### Projektintern, aber zitierbar

**Dietz et al. 2020** und **Zorn et al. 2025** stehen in der
Gesamtzusammenfassung mit konkretem Bezug: die abweichenden Frequenzen
(2,4 MHz bzw. 1,3 bis 2 MHz) und der Wert R_Coil = 1,07 Ω, der laut
Zusammenfassung **nicht** als Vergleich taugt, weil er ein Eingabeparameter
eines globalen Plasmamodells ist und kein Wechselstromwiderstand.

Das ist ein gutes Argument und gehört in Kapitel 5, Abschnitt
*Spulenwiderstand*. Es braucht aber beide Arbeiten als Zitat. Beide sind im
Institut greifbar.

### Schon in `references.bib`, nur noch zu verwenden

Die acht Datenblatt-Einträge (`schott_duran2026`, `matweb_epoxyglass2026`,
`dupont_kalrez2026`, `victrex_peek2026`, `matweb_molybdenum2026`,
`dupont_teflon2020`, `aximmica2026`, `coorstek_ad962026`) decken die
Werkstoffgrenzen ab. In Kapitel 4 und 5 werden Temperaturen gegen genau
diese Grenzen bewertet, ohne sie zu zitieren — dort gehören die
vorhandenen Schlüssel hin.

**Ein Eintrag fehlt:** glasgebundener Glimmer für die Spulenstäbe. Das ist
ein anderes Werkstoffsystem als die Muskovit-Scheibe, und der bestehende
`aximmica2026`-Wert darf dafür nicht wiederverwendet werden. Das steht
bereits als offener Punkt in Kapitel 2.

### Wofür ich keinen Vorschlag habe

- **Der Stoßquerschnitt 1,18e-19 m²** wird in der Herleitung selbst als
  „Literaturmittel und keine Rechnung" bezeichnet. Woher der Wert kommt,
  steht nirgends. Mit den LXCat-Daten ist er ohnehin ersetzt — in der
  Arbeit sollte der LXCat-Weg stehen und der alte Wert höchstens als
  Ausgangspunkt.
- **Die Emissionsgrade** (Cu 0,06 bzw. 0,3, Glas 0,9, Mo 0,2, Alu 0,07)
  haben keine Quelle. Ihr Einfluss liegt laut Sensitivitätsstudie unter
  30 K zusammen, also unkritisch — aber genannt werden sollten sie mit
  Herkunft.
- **`f_wand` = 0,22 und `h_anb` = 2000** sind Annahmen, keine
  Literaturwerte, und als solche bereits dokumentiert. Sie brauchen kein
  Zitat, sondern den Hinweis auf die Sensitivitätsstudie.

---

## Was ich zuerst tun würde

1. **LXCat-Zitate nachtragen.** Neun Einträge, der Wortlaut steht fertig in
   der Exportdatei. Das ist eine Pflicht, keine Stilfrage, und in einer
   Stunde erledigt.
2. **Die vorhandenen Datenblatt-Schlüssel in Kapitel 4 und 5 verwenden.**
   Die Einträge existieren schon.
3. **Kapitel 6 aus seinem eigenen TODO schreiben.** Alle vier Bausteine
   liegen vor, die Notiz ist die Gliederung.
4. **Kapitel 3 zu Kapitel 2 schlagen**, wie die Notiz vorschlägt.
5. **Die Lötfrage klären** — sie blockiert den `\todo` in Kapitel 5 und
   Befund C3 in `Ergebnisse/` gleichermaßen.

Die restlichen Referenzen (COMSOL, Drude, Wheeler, Nagaoka, Richardson,
BOLSIG+, ISO 3601, Dietz, Zorn) sind klassische Nachschlagearbeit und
lassen sich in einem Durchgang erledigen.
