# Spezialisierungsmodul-Bericht: Gesamtprüfung

Stand 14.12.2026. Geprüft wurde `C:\Users\kw\Documents\Spezialisierungsmodul\`
auf Stand des Commits `987cdb9` (Build vom 12.12.2026): die sieben Kapitel­dateien,
der Anhang und `references.bib`. Der Bericht selbst liegt nicht in diesem Repo.

Kapitelnummern wie im PDF: die Dateien `04_…` bis `07_…` sind dort Kapitel 3 bis 6.

Vier Durchgänge:

1. **Zitate und Verweise**, maschinell gegen `references.bib` und alle `\label`
2. **Quellen**, bibliographisch und, wo möglich, inhaltlich
3. **Rechnungen**, alle nachrechenbaren Zahlen mit Wolfram Language
4. **Sprache**, mit DeepL Write und eigener Durchsicht

Was ich **nicht** prüfen konnte: den Inhalt der Bücher an den genannten Stellen
(Lieberman, Bergman, Roloff/Matek, Moore liegen nicht digital vor), die
Normtexte und alle COMSOL-Ergebnisse selbst. Die COMSOL-Zahlen sind nur auf
innere Stimmigkeit geprüft.

---

## 1. Gesamturteil

Seit der Kapitelprüfung vom 07.12. hat sich die Belegsituation grundlegend
verbessert. Damals trugen Kapitel 4 und 5 zusammen eine einzige
Literaturstelle, jetzt sind es 31 zitierte Einträge, und kein Zitat und kein
Querverweis ist kaputt. **Die Rechnungen sind durchweg richtig.** Von rund
60 nachgerechneten Zahlen weichen nur drei über die Rundung hinaus ab
(Abschnitt 4).

Abgabereif ist der Bericht trotzdem nicht, und das liegt am Rahmen, nicht an
der Substanz:

| Teil | Zustand |
|---|---|
| Kap. 1 Einleitung | ein Absatz, bricht vor Problemstellung, Ziel und Gliederung ab |
| Kap. 2 Grundlagen | geschrieben, Tabelle 2.1 hat sechs offene Zeilen (`?`) |
| Kap. 3 Konstruktion | fertig, gut belegt |
| Kap. 4 Simulation | fertig, gut belegt, 10 Belege nur als TODO-Kommentar |
| Kap. 5 Diskussion | nur „Model Limitations", der eigentliche Abgleich fehlt |
| Kap. 6 Fazit | leer |
| Anhang A–E | fertig |

Die Substanzkapitel 3 und 4 mit Anhang sind inhaltlich stark: Jede
Entscheidung wird mit einer Abschätzung begründet, Modellgrenzen werden
offen benannt, und die Validierung (Strahlungsreferenz, Energiebilanz,
Netzstudie, Prüfstandsvergleich) ist für ein Spezialisierungsprojekt
ungewöhnlich gründlich. Was fehlt, ist der Text, der sagt, *wozu* das alles
dient (Einleitung), und *was daraus folgt* (Diskussion, Fazit).

---

## 2. Zitate und Querverweise (maschinell)

| Prüfung | Ergebnis |
|---|---|
| `\cite`-Schlüssel ohne Bib-Eintrag | **keine** |
| `\ref`/`\autoref` ohne `\label` | **keine** |
| Biber-Lauf | ohne Warnung, 31 Schlüssel |
| Bib-Einträge nie zitiert | 16, davon 14 nur in TODO-Kommentaren (gewollt, siehe `references.bib` Z. 309) sowie `schott_duran2026` (veraltet, Glas ist Quarz) und der Mustereintrag `example2026` im Kommentar |
| Abbildungen ohne Textverweis | `fig:koppeltest-overview`, `fig:rfn-cutaway`, `fig:suspension-context` |

Jede Abbildung sollte im Text mindestens einmal angesprochen werden. Die drei
oben stehen nur da.

---

## 3. Quellen

### 3.1 Fehler im Eintrag

| Eintrag | Problem | Korrektur |
|---|---|---|
| `lxcat_istlisbon` | `pages = {1}` ist falsch | Artikelnummer `012007`, DOI `10.1088/1742-6596/565/1/012007` |
| alle `lxcat_*` | URL ohne `https://`, im PDF ein toter Link | `https://www.lxcat.net/…` |
| `dupont_kalrez2026` | Autor DuPont, URL aber ein Händler (Marco Rubber). Die Fußnote „FFKM 250–316 °C" steht in keinem 6375-Datenblatt | DuPont-Datenblatt direkt verlinken, Bandbreite eigens belegen oder streichen |
| `dupont_teflon2020` | ebenfalls auf Händlerserver (crp.co.uk) | Original-URL von Chemours/DuPont, falls auffindbar |
| `din_9021` | DIN 9021 gilt meines Wissens als ersetzt durch DIN EN ISO 7093-1 (nicht per Suche bestätigt) | Status bei DIN Media prüfen, ggf. auf ISO 7093-1 umstellen |
| Normen allgemein | `iso_286`, `iso_3601`, `iso_4762`, `vdi_2230` ohne Ausgabejahr, Notiz „prüfen" steht noch drin | Ausgabejahr eintragen, `note` entfernen |
| `roloff_matek2025` | Autoren bestätigt (Spura, Fleischer, Wittel, Jannasch). Die gefundene Druck-ISBN ist 978-3-658-46491-2. 978-3-658-46492-9 ist vermutlich die eBook-ISBN | Gegen Impressum prüfen |

### 3.2 Zitat stützt die Aussage nicht oder nur teilweise

| Stelle | Problem |
|---|---|
| Kap. 3, Abschn. Aperture clamping, und Anhang A, Gl. (A.x) `eq:preload` | $F_V = M_A/(K d)$ mit „nut factor" $K≈0{,}2$ ist die angelsächsische Kurzformel (Shigley), **nicht** das Verfahren der VDI 2230, die mit getrennten Reibwerten $μ_G$, $μ_K$ rechnet. Entweder VDI-2230-Formel verwenden oder eine Quelle für die Kurzformel zitieren |
| Kap. 3, Thermal management: „0,15 mm mica washer \cite{aximmica2026}" | Die Dicke ist eine Konstruktionsentscheidung, der Hersteller belegt sie nicht. Zitat nur an die Wärmeleitfähigkeit hängen |
| Kap. 3: „glass transition of GFK \cite{matweb_epoxyglass2026}", Tab. 2.1: 130 °C | Tab. 2.1 gibt eine Dauergebrauchstemperatur, der Text spricht von Glasübergang. Kap. 4 nennt dann 120–140 °C Glasübergang **ohne Quelle**. Begriffe trennen, Tg eigens belegen |
| Anhang A, PEEK-Scherfestigkeit 35–50 MPa „warm to cold" \cite{victrex_peek2026} | Victrex gibt meines Wissens einen Raumtemperaturwert um 53 MPa. Wert und Temperaturabhängigkeit im Datenblatt nachsehen |
| Anhang B, Tab. 14.1 Lieberman: N₂ $A=11{,}8$, $B=325$ | Häufig zitiert werden für N₂ $A=12$, $B=342$ cm⁻¹ Torr⁻¹. Im Buch nachsehen. Das Ergebnis ändert sich kaum (mit $A=12$: 0,39 → 0,385 mbar·cm) |
| Anhang C, „Equation 13.24" Bergman | Nummer im Buch prüfen. Die Zweiflächen-Formel steht in der 7. Auflage nach meiner Erinnerung als Gl. 13.23, die Tabelle 13.3 stimmt |
| Kap. 1: „below 250 km \cite{andreussi2022}" | **bestätigt.** Die Abstract-Seite der Autoren nennt genau 250 km. |

### 3.3 Aussagen ohne Beleg im Fließtext (nicht in TODO erfasst)

- Kap. 4: Glasübergang Epoxid 120–140 °C, Verfärbung 180/220 °C (TODO existiert nur für 180/220)
- Kap. 3: „eddy current worth 12 % of the metal loss" bei geschlossenem Deckel. Das ist offenbar eine eigene COMSOL-Rechnung und sollte als solche gekennzeichnet werden
- Kap. 3: $C ≈ 1900$ J/K, Herkunft der Masse nicht genannt (≈ 2,1 kg Aluminium)
- Kap. 5: „α ≈ 0,47" für $R_\text{ac} ∝ ρ^α$. Bei reinem Skineffekt wäre α = 0,5, also Herkunft nennen
- Anhang B: Paschen und Townsend gelten für Gleichfeld. Für die HF-Spannung an der Spule ist das eine Näherung, das sollte ein Satz einräumen

### 3.4 Offene TODO-Belege

Es gibt 28 TODO-Notizen, davon 14 mit bereits eingetragenem Bib-Vorschlag. Für
diese 14 fehlt nur das Lesen der Stelle. Die Liste steht in
`references.bib` ab Zeile 308. Am dringendsten, weil Kernaussagen daran hängen:

1. `piejak1992` / Lieberman Kap. 12: Transformatormodell und $η_k$
2. `matula1979`: Leitfähigkeit Cu und Temperaturgang
3. `itu_rr2024`: ISM-Frequenzen
4. `richardson1911` / `roache1994`: Netzstudie

### 3.5 Literatur über alphaXiv

Eine Suche nach Arbeiten zu RF-Neutralisatoren und Gitterionentriebwerken
lieferte zwei Arbeiten, die zum Koppeltest passen. Gelesen habe ich nur die
Kurzfassungen. Beide könnten die Einleitung oder den Ausblick stützen:

- arXiv 2306.16693: kinetische Simulation der Strahlneutralisation im Vakuumtank
- arXiv 2509.10738: RIT-2.5, Experiment und PIC (Goethe-Universität)

Preprints bitte im Register von `BELEGE.md` als nicht begutachtet führen.

---

## 4. Rechnungen (Wolfram Language)

Nachgerechnet mit CODATA-Konstanten. ✓ heißt: im Rahmen der angegebenen
Stellen gleich.

### 4.1 Stimmt

| Größe | Bericht | nachgerechnet |
|---|---|---|
| Skintiefen, Tab. E.2 (alle 12 Werte) | 33/18/10 … 213/116/67 µm | 32,6/17,7/10,2 … 212,7/115,5/66,7 ✓ |
| $n_g$ bei 0,02 mbar, 430 K | 3,37·10²⁰ m⁻³ | 3,369·10²⁰ ✓ |
| $\bar v_e$ bei 4,5 eV | 1,42·10⁶ m/s | 1,420·10⁶ ✓ |
| $ν_m$, $ν_m/2π$ | 5,64·10⁷ s⁻¹, 8,98 MHz | 5,643·10⁷, 8,98 ✓ |
| $f_{pe}$ | 5,31 GHz | 5,31 ✓ |
| $σ_\text{DC}$ | ≈ 173 S/m | 174,9 ✓ |
| Drude-Tabelle E.3 (Re σ und Im/Re, 5 Zeilen) | 166/146/53/17/8 | 166,6/145,9/53,3/17,3/8,1 ✓ |
| $f_\text{opt} = \sqrt3\,ν_m/2π$ | 15,5 MHz | 15,55 ✓ |
| Herleitung Gl. `eq:closed-form` | | ✓ (log. Ableitung geprüft) |
| Leistungskette 13,56 MHz | 8,10 / 31,2 / 39,3 W, 7,75 A | ✓ |
| Kette $G$, finales Design | 0,32 W/K | 0,322 ✓ |
| $ΔT = 30/0{,}32$ | ≈ 93 K | 93,1 ✓ |
| $τ = C/G$, ΔT nach 1 h | 1,6 h, ≈ 43 K | 1,64 h, 42,5 K ✓ |
| $h_\text{eff}$ | 224 bzw. 241 W/m²K | ✓ |
| Federrate, Kraft | 4,63–4,83 N/mm, 13,7–14,2 N | ✓ |
| $k$, τ nominal, τ max | 1,18, 509 MPa, 626 MPa | 1,179, 508,8, 625,9 ✓ |
| Blocklänge, Reserve | 4,2 mm, 0,6 mm | ✓ |
| Flächenpressung GFK | 0,18 MPa | 0,177 ✓ |
| O-Ring Kräfte | 580–1170 N, 290–1170 / 30–120 N | ✓ |
| Vorspannung M2 | 25 / 50 / 250 N | ✓ |
| Gewinde-Ausreißkraft | 300–440 N | 305–436 ✓ |
| Paschen-Schwelle, 3,9 m, 0,013 mbar, 9,8 mbar | | 0,392 / 3,92 / 0,0131 / 9,81 ✓ |
| Glas nur Strahlung | ≈ 220 °C | 218 °C ✓ |
| Spule im Vakuum, ε = 0,06 | ≈ 485 °C | 485 °C ✓ (mit 11 W und Drahtoberfläche 0,010 m²) |
| Deckel ε-Faktoren, Öffnung | 0,05 / 0,67, 10–24 W | ✓ |
| Glimmer-Serienschaltung | 233 W/m²K | 232,6 ✓ |
| Zuleitungen, Pins | 0,087 / 0,035 / 0,0044 / 0,025 W/K | ✓ |
| Passung Ø80 H7/g6 | 10–59 µm, 18–105 K, 5–32 K | ✓ |
| $n_e$-Untergrenze | 3,9·10¹⁷ m⁻³ | 3,92·10¹⁷ ✓ |
| Spulenspannung 13,56 / 27,12 MHz | 650 / 1091 V | 647 / 1090 ✓ |
| ρ_Cu bei 250 °C, $R_\text{ac}$ | 1,9×, +35 % | 1,90, +35 % ✓ |
| Druckskalierung Tab. 4.2 | | ✓ (alle 8 Werte linear) |
| Randbereich $(R_\text{coil}/R_\text{air})^3$ bei 80 mm | 4,6 % | 4,6 ✓ |

### 4.2 Stimmt nicht

| Stelle | Bericht | richtig | Hinweis |
|---|---|---|---|
| Anhang A, Abhebesicherheit | **1,1–2,1** | **1,0–2,0** | mit dem eigenen $F_\text{ext}≈150$ N: 150/148,6 und 300/148,6. Bei 1,0 gibt es **keine** Reserve, das sollte der Text sagen. Gleiche Zahl in Kap. 3 |
| Kap. 4 / Kap. 5, Eigenresonanz | 29–40 MHz | **29–43 MHz** | $L$ = 1,34–1,41 µH, $C$ = 10–21 pF |
| Tab. 4.3 `tab:design-variants`, Spalte „Change" | −70, −57, −49, −14 | aus den Spalten: −69, −56, −48, −15 | Wohl aus ungerundeten Werten. Entweder eine Nachkommastelle zeigen oder aus den gerundeten Werten bilden, sonst rechnet ein Leser nach und stolpert |

### 4.3 Kleinere Unstimmigkeiten

- **Drei verschiedene Werte für dieselbe geschlossene Formel:** 15,5 MHz
  (Text), 15,7 MHz (Abschn. LXCat und Abb. 4.x „earlier value"), 15,8 MHz
  (Kommentar). Und $ν = 5{,}7·10^7$ s⁻¹ in der Bildunterschrift
  `fig:quality-curve` gegen 5,64·10⁷ sonst. Falls 15,7 ein älterer Stand
  mit anderem ν ist, das so sagen.
- „single-ν closed form underestimates the optimum by about 20 %": Die
  geschlossene Formel gibt 15,5 MHz und liegt damit **über** Biagi/EL
  (14,5). Unklar, wogegen die 20 % gemessen sind.
- „roughly 3.5 times better than … 2 MHz": Aus Tab. E.4 folgt 3,7
  (Edelstahl) bzw. 4,2 (Aluminium). Die Aussage steht beim Aluminium-Ergebnis.
- Erstes Design, Kette: 0,024 W/K, im Text und in der Tabelle 0,025.
- Ringfläche r = 40–45 mm: π(45²−40²) = 1335 mm², nicht 1338. Falls 1338
  aus dem CAD stammt, so belassen.
- Bei 30 W durch die Aufhängung: Laut Tab. 4.4 fließen im Koppeltest nur
  21–23 W durch den Unterring. Die 93 K sind damit konservativ, das könnte
  ein Halbsatz sagen.
- Zuleitungen: Bei 410 °C ergibt sich 9,75 W, also eher „4 to 10 W".
- Federauslastung „about 64 %": 626/1000 = 62,6 %.

### 4.4 Inhaltlicher Widerspruch

**Kap. 2 gegen Kap. 4:** Kap. 2 sagt „most of the absorbed power reaches
the vessel wall instead of leaving with the electron current". Kap. 4 setzt
$f_\text{wall} = 0{,}22$ als *worst case* und hält einen großen optischen
Anteil für plausibel. Beides zugleich geht nicht. Kap. 2 sollte sagen, dass
die Leistung als Wandlast **und** Strahlung im Gefäß bleibt und kaum mit dem
Elektronenstrom abfließt.

**Kap. 1, erster Satz:** „higher specific impulse … because the *thrust*
does not depend on the energy stored in the propellant" ist physikalisch
schief. Gemeint ist die *Austrittsgeschwindigkeit*.

**Kap. 5, TODO-Kommentar:** spricht noch von Viton. Verbaut ist FFKM.

**Bildunterschrift `fig:temperatures-4mhz`:** zeigt noch die Sn60Pb40-Linie
bei 183 °C. Die Spulenenden sind inzwischen hartgelötet. Als historischer
Stand vertretbar, dann aber in der Unterschrift so kennzeichnen.

---

## 5. Sprache und Stil

### 5.1 DeepL Write

DeepL hat sechs repräsentative Absätze korrigiert. Echte Fehler fand es nur
einen, und der ist ein Germanismus:

> „How strongly the coil depends on radiation **shows** the bench test of the
> old coil."

Das ist deutsche Wortstellung (Objekt vorn, Verb an zweiter Stelle). Im
Englischen wird die Testmessung zum Objekt. Richtig: „The bench test of the
old coil **shows** how strongly …" oder „… is shown by the bench test".

Die übrigen Änderungen waren Kommas nach Einleitungsgliedern, das ist
Geschmackssache. **Zweimal hat DeepL den Sinn verfälscht:** „The springs" →
„The spring", „coil formers" → „coil former" (es sind vier). Und der
Modus „academic" machte aus dem Germanismus-Satz „the dependency of coil
strength on radiation levels", also etwas völlig anderes. **DeepL taugt hier
nur zur Grammatikprüfung, nicht zum Umformulieren.**

### 5.2 Weitere Germanismen (eigene Durchsicht)

| Stelle | steht | besser |
|---|---|---|
| Anh. A | „can therefore not pull" | „therefore cannot pull" |
| Kap. 3, Anh. A, mehrfach | „after EN 13906-1", „after Lieberman" | „according to", „following" |
| Kap. 3 | „in the order of 1 kV" | „of the order of 1 kV" |
| durchgehend | „Koppeltest" | im Englischen einmal einführen („coupling test (Koppeltest)") und dann einheitlich. Kap. 3 schreibt beides |
| Kap. 3, Requirements | „the hole grid of the tank rails discrete positions along it" | Verb fehlt: „… gives discrete positions" |

### 5.3 Klingt es menschlich, klingt es nach dir?

Ob es nach *dir* klingt, kann ich nur bedingt beurteilen. Mir liegt kein Text
vor, von dem sicher ist, dass du ihn ohne Hilfe geschrieben hast. Was sich
feststellen lässt:

**Was für einen menschlichen, eigenen Text spricht:** kurze, sachliche Sätze,
keine Gedankenstriche, keine Füllwörter wie „crucial", „notably" oder
„delve". Die Historie bleibt sichtbar („the first design used …", „an early
estimate gave …"), und Sackgassen und Fehler werden offen benannt (die
Kopplung mit Faktor 29, die inaktiven Strahlungsknoten). Das liest sich
nach jemandem, der das Modell selbst gebaut hat. Auch die Germanismen sind,
paradoxerweise, ein Echtheitsmerkmal.

**Was maschinell wirken kann**, weil es sich wiederholt:

- Kontrastformel „X, not Y" bzw. „rather than": 16 Mal auf rund 12 700 Wörter
- Pointierte Schlusssätze im Stil eines Aphorismus: „What remains is creep:",
  „The margin carries the conclusion regardless", „The thread is not the
  limiting element.", „Six additional holes were as effective as the change
  of material.", „Bench temperatures in air cannot be transferred to vacuum
  operation." Jeder für sich ist gut, gehäuft wirken sie wie ein Muster
- „only" 40 Mal, „about" 45 Mal. „about" ist bei Abschätzungen korrekt, „only"
  wertet und lässt sich oft streichen
- Sehr gleichmäßiger Satzrhythmus, kaum ein langer, verschachtelter Satz. Das
  ist gut lesbar, aber auffällig einheitlich über alle Kapitel

Mein Vorschlag: Die Aphorismen auf zwei, drei Stellen reduzieren, an denen
die Pointe wirklich trägt, und in Einleitung und Diskussion bewusst in der
eigenen Stimme schreiben. Dort entscheidet der Leser, wer der Autor ist.

---

## 6. Reihenfolge der Arbeit

1. **Einleitung fertigschreiben** (Problem, Ziel, Vorgehen, Gliederung). Das
   trägt am meisten, weil der Rahmen fehlt.
2. **Diskussion schreiben**: Temperaturen aus Tab. 4.4 gegen Tab. 2.1, Marge,
   Betriebsgrenzen. Das Material steht schon in Kap. 4.
3. **Fazit.**
4. Die drei Rechenfehler aus 4.2 und den Widerspruch aus 4.4 korrigieren.
5. Bib-Einträge aus 3.1 korrigieren. Das ist mechanisch und in einer halben
   Stunde erledigt.
6. Die 14 vorgeschlagenen Belege lesen und vom Kommentar in den Text holen.
7. Tab. 2.1: die sechs `?` füllen, vor allem Quarzglas und Hartlot.
8. Sprachdurchgang nach 5.2 und 5.3.

---

## 7. Erledigt am 14.12.2026

Im Bericht korrigiert, noch nicht committet:

| Datei | Änderung |
|---|---|
| `04_mechanical_design.tex`, `appendix_a.tex` | Abhebesicherheit 1,1–2,1 → **1,0–2,0**, mit dem Zusatz, dass beim kleineren Moment keine Reserve bleibt |
| `04_mechanical_design.tex`, `appendix_a.tex` | Federauslastung 64 % → 63 % |
| `04_mechanical_design.tex` | Kette erstes Design 0,025 → 0,024 W/K |
| `05_thermal_simulation.tex`, `06_discussion.tex` | Eigenresonanz 29–40 → 29–43 MHz |
| `05_thermal_simulation.tex` | Tab. `tab:design-variants`: Differenzen aus den gezeigten Werten gebildet (−69, −56, −48, −15) |
| `appendix_a.tex` | Wärmestrom Zuleitungen 4–9 → 4–10 W |
| `references.bib` | `lxcat_istlisbon`: Artikelnummer 012007 und DOI; alle LXCat-URLs mit `https://` |
| `preambel.tex` | URL-Umbruch im Literaturverzeichnis erlaubt; zwei MatWeb-URLs ragten über den Rand |

PDF neu gebaut, ohne Fehler und ohne offene Zitate. Ein Überstand von 7 pt bleibt
bei der MuroranIT-URL.

**Noch offen**, weil es eine Entscheidung oder eine Quelle braucht: alles aus
3.1 außer LXCat (Händler-URLs, Normjahre, DIN 9021, ISBN), 3.2 (VDI-2230-Formel,
Begriffe Tg und Gebrauchstemperatur), 4.3 (15,5/15,7/15,8 MHz, „20 %",
„3.5 times") und 4.4 (Widerspruch zu f_wall, erster Satz in Kap. 1).

---

## Quellen dieser Prüfung

- Andreussi et al. 2022, Volltext: <https://link.springer.com/article/10.1007/s44205-022-00024-9>
- 250-km-Angabe: <https://www.iris.sssup.it/handle/11382/567359>
- Roloff/Matek 27. Aufl., Autoren: <https://bib-pubdb1.desy.de/record/640747>
- Roloff/Matek, Druck-ISBN: <https://www.schweitzer-online.de/en/buch/Spura/RoloffMatek-Maschinenelemente/9783658464912/A71824077/>
- alphaXiv: arXiv 2306.16693, 2509.10738
- Rechnungen: Wolfram Language, CODATA-Konstanten, Eingangsgrößen aus dem Bericht
- Sprache: DeepL Write (EN-GB), sechs Absätze
