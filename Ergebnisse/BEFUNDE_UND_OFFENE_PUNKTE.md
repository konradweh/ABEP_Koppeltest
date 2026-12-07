# Befunde und offene Punkte

Was beim Sortieren der Ergebnisse am 25.11.2026 aufgefallen ist. Nach
Dringlichkeit sortiert.

---

## A. Fallstricke in den Daten

Diese acht koennen zu falschen Aussagen fuehren, wenn man sie nicht
kennt. A1 bis A3 stammen aus den Daten selbst, A4 bis A8 aus den
Projektdokumenten im Claude-Projekt „ABEP".

### A1 — Im Nachtsweep nur `Tkorr_*` verwenden, nie `T_max_*`

**Betrifft:** `03_Thermik_Sweep_und_Betriebskarten/Tabellen/`
`nachtsweep_druckvariation_rohdaten.csv`, Abbildung 15.

Das Thermikmodell hat die Plasmaleistung im Nachtlauf als `eta_k`·`P_in` mit
dem Standardwert `eta_k` = 0,88 angesetzt statt aus dem EM-Ergebnis. Die
Waermelast war damit falsch. Erkennbar daran, dass bei 14 A fuer 0,02 / 0,04
/ 0,07 / 0,1 mbar viermal **exakt** 523,3 K Glasmaximum herauskommt, obwohl
die echte Plasmaleistung 28 bis 114 W ueberstreicht.

Die `Tkorr_*`-Spalten sind nachtraeglich per Regression ueber alle 136 Punkte
korrigiert. Kreuzvalidierungsfehler: 1,2 K Glas, 3,4 K Spule, hoechstens
0,2 K fuer Dichtring, Blende und Klemmring.

> **Fuer kuenftige Sweeps:** pruefen, ob die Thermiklast aus dem EM-Ergebnis
> kommt. Artefakt-Test: haengt ein Bauteilmaximum bei festem Strom
> ueberhaupt nicht vom Druck ab, stimmt die Last nicht.

### A2 — Betriebskarten ueber den Strom aufspannen, nicht ueber die Leistung

**Betrifft:** Abbildungen 13 und 15, jede kuenftige Betriebskarte.

Der heisseste Punkt liegt **nicht** bei voller Leistung. 0,1 mbar, 8 MHz,
14 A bringen nur 128,7 W ins Plasma, die Spule erreicht aber 641,5 K — mehr
als jeder 150-W-Punkt (hoechstens 615,3 K). Ursache ist die Stromgrenze bei
schlechter Kopplung. Eine Karte ueber `P_in` wuerde das Maximum verfehlen.

### A3 — Amplitude und Effektivwert nicht verwechseln

**Betrifft:** alle Abbildungen und Tabellen mit Strom.

Der Faktor ist Wurzel zwei. Abbildung 03 und 10 tragen den **Effektivwert**
auf, Abbildung 12, 13 und 15 die **Amplitude**. Die Tabellen fuehren beide
Spalten. Die Achsenbeschriftung unterscheidet `I` von `Î`.


### A4 — Die „Ist-Zustand"-Zahlen sind unbestaetigt, nicht belegt

**Betrifft:** Abbildungen 01, 02, 03, 04, 05 und die Tabellen
`em_frequenzreihe_edelstahl_unterring_150W.txt` sowie
`metallverlust_nach_bauteil_4MHz.txt`.

**Status: am 28.11.2026 aus `rfn-sweep41-befund.md` und
`rfn-annahmen-audit.md` uebernommen. Korrigiert eine zu feste Darstellung
in dieser Sammlung.**

Die acht als „Ist-Zustand" gefuehrten Zeilen des 41-Punkt-Sweeps sind nicht
etwa eine Edelstahl-Rechnung, die die Schliessprobe nicht bestand. Das
Modell war **elektrisch die ganze Zeit in der Aluminium-Konfiguration**.
Der Beweis steht im Befunddokument: das aus der Feldloesung
zurueckgerechnete `P_met_ref` trifft in jeder der acht Zeilen den Wert der
Aluminium-Reihe, und auch der gemessene Kopplungsgrad ist mit ihr
identisch. Die Zeilen sind dieselbe Elektrik, nur mit einem zu klein
gewaehlten Spulenstrom gefahren.

Die Ursache nennt das Audit beim Namen:

> Die Fallbezeichnungen „Ist-Zustand" und „Weg B" meinten von Anfang an
> zwei Dinge gleichzeitig: einen **thermischen** Zustand (`k_tr`, `k_st`,
> `h_anb`) und einen **elektrischen** (Werkstoff des Unterrings, und damit
> `eta_k` und `P_met_ref`). Im Modell schaltet der Sweep aber nur den
> thermischen Teil um.

Fuer die separate EM-Frequenzreihe `rfn_01` gilt deshalb: ihre Werte
`eta_k` = 0,7111 bis 0,8918 und `P_met_ref` = 1,7370 bis 9,3115 stammen aus
einem **frueheren Modellzustand** mit Edelstahl-Unterring und sind in der
jetzigen Datei nie nachgerechnet worden.

> **Sie sind nicht widerlegt, aber unbestaetigt.** So und nicht staerker
> gehoeren sie in die Arbeit. Der Vergleich Edelstahl gegen Aluminium in
> den Abbildungen 01 bis 03 steht damit auf einem Bein, das noch nicht
> nachgerechnet ist.

**Zu tun:** fuer die Ist-Reihe das Modell elektrisch auf Edelstahl
umstellen, vermutlich ueber die Leitfaehigkeit an der
Impedanz-Randbedingung des Unterrings, und die Leitfaehigkeit als eigene
Zeile in den Sweep aufnehmen. Die Schliessprobe entscheidet dann in einem
einzigen Lauf, ob es gegriffen hat.

### A5 — Der Imaginaerteil der Plasmaleitfaehigkeit fehlt moeglicherweise im Modell

**Betrifft:** alles oberhalb von rund 9 MHz, also genau den Bereich, in dem
das Optimum liegt.

**Status: offen, aus `rfn-plasmaleitfaehigkeit-herleitung.md` (12.11.2026).**

Die Drude-Leitfaehigkeit ist komplex. Der Imaginaerteil beschreibt die
Traegheit der Elektronen und damit die Abschirmung:

| f [MHz] | Re sigma | Im sigma | \|Im/Re\| |
|---|---|---|---|
| 2,00 | 164 | 36 | 0,22 |
| 4,00 | 144 | 64 | 0,45 |
| 10,00 | 78 | 86 | 1,11 |
| 13,56 | 54 | 79 | 1,51 |
| 27,12 | 18 | 51 | 3,02 |
| 40,68 | 8 | 36 | 4,53 |

**Oberhalb von etwa 9 MHz ist der Imaginaerteil groesser als der
Realteil.** Traegt das Plasmagebiet im Modell nur eine reelle
Leitfaehigkeit bei relativer Permittivitaet 1, fehlt dieser Anteil
vollstaendig.

Sichtbar an der Eindringtiefe:

| f [MHz] | aus sigma allein | volle Antwort (c/omega_pe) |
|---|---|---|
| 4,00 | 20,8 mm | 9,0 mm |
| 13,56 | 18,7 mm | 9,0 mm |
| 40,68 | 27,7 mm | 9,0 mm |

Mit rein reeller Leitfaehigkeit waechst die Eindringtiefe oberhalb von
10 MHz wieder an, weil `sigma_p` schneller faellt als `omega` steigt. Mit
der vollen Antwort bleibt sie bei rund 9 mm.

> **Zu tun:** nachsehen, welche relative Permittivitaet das Plasmagebiet im
> Modell traegt. Steht dort 1, betrifft das die obere Haelfte des
> Frequenzbereichs. Die Richtung der Korrektur laesst sich ohne Rechnung
> nicht angeben — staerkere Abschirmung draengt den Strom in eine duennere
> Randschicht, erhoeht also den Verlust je Strom, veraendert zugleich aber
> die eingekoppelte Gesamtleistung.

### A6 — Die Grenzleistungen sind eher optimistisch

**Betrifft:** `03_Thermik_Sweep_und_Betriebskarten/Tabellen/`
`grenzleistung_weichlot_183C.txt`.

**Status: aus `rfn-annahmen-audit.md`.**

`sigma_p` wird ueber die ganze Leistungsleiter von 40 bis 150 W
festgehalten. In Wirklichkeit waechst die Elektronendichte mit der
absorbierten Leistung. Bei kleiner Leistung ist `Re sigma_p` also kleiner
als modelliert, damit `R_plasma` kleiner, der noetige Strom groesser und
die Spule heisser als gerechnet.

Das Audit nennt das die **schwerwiegendste offene Annahme**. Die
Frequenzreihe bei festen 150 W ist davon kaum betroffen, weil `sigma_p`
dort wie vorgesehen mit der Frequenz variiert.

Gegenlaeufig, aber kleiner: die lineare Interpolation auf 183 °C
unterschaetzt die Grenzleistung leicht, weil die Strahlung die Kurve
zwischen 60 und 90 W nach unten kruemmt.

### A7 — Zwei duenne Schichten, die man nicht verwechseln darf

**Status: am 28.11.2026 geklaert.**

Im Projekt gibt es **zwei** verschiedene isolierende Scheiben unter der
Blende. Sie gehoeren zu verschiedenen Modellstaenden und duerfen nicht
vermischt werden.

| | Al2O3-Scheibe | Glimmerscheibe |
|---|---|---|
| Modell | V11, Traeger-Modell | V12, Unterring-Modell |
| Parameter | `h_scheibe`, `scheibe_al2o3` | `t_mi`, `k_mi`, `r_mi_i`, `h_mi` |
| Schicht in den Sweeptabellen | „Blende auf Traeger", `h_kont` 500 W/(m²K), Rechendicke 1e-4 m | nicht vorhanden |
| Zustand | **deaktiviert** | **nie gerechnet** |

**Die Al2O3-Scheibe (V11).** Laut `rfn-annahmen-audit.md` ist der Knoten
`h_scheibe` deaktiviert, weil seine Auswahl auf der ganzen Fuge
Blende/Traeger wirkt statt nur unter der Scheibe. In den
Sweep-Parametertabellen taucht die zugehoerige duenne Schicht „Blende auf
Traeger" mit dem Kommentar „wirkt zurzeit nicht" auf, weil
`scheibe_al2o3` sie vollstaendig ueberschreibt. Ungeklaerte Diskrepanz
zwischen gemeinter und implementierter Geometrie.

**Die Glimmerscheibe (V12).** Vollstaendig spezifiziert in
`Projektdokumente/rfn-comsol-v12-unterring.md`, Abschnitt 4 und 10. Sie
gehoert zum Unterring-Modell, in dem Traeger und Edelstahlring zu einem
Aluminiumteil verschmolzen sind. Einzelheiten in
`../00_Modelle_und_Geometrie/LIESMICH_modelle.md`, Modell C.

> Mein frueherer Eintrag hier hatte beide fuer dieselbe Sache gehalten und
> `h_scheibe` als moegliche Spur zur Glimmerscheibe gefuehrt. Das war
> falsch: `h_scheibe` ist die **Al2O3**-Scheibe im V11-Traeger-Modell.

### A8 — Mit gemessenem Skineffekt-Exponenten liegt das analytische Optimum bei 16,6 MHz

**Betrifft:** Abbildung 02 und `modellkennwerte_und_validierung.txt`, wo
15,8 MHz steht.

Die geschlossene Form lautet `omega_opt` = `nu_m`·sqrt((2−`alpha`)/`alpha`).
Mit dem **angenommenen** `alpha` = 0,5 ergibt das 1,732·`nu_m` und damit
15,8 MHz. Mit dem **gemessenen** `alpha` = 0,465 sind es 1,817·`nu_m`, also
4,9 Prozent mehr und rund **16,6 MHz**.

Beide Zahlen bleiben innerhalb der Unsicherheit von `nu_m`, aber der
Exponent ist jetzt eine gemessene Modellgroesse statt einer Annahme. Der
Abstand zur numerischen 15,1 MHz waechst dadurch leicht.

---

## B. Luecken

### B1 — Zu Abbildung 16, 17 und 18 fehlte die Datengrundlage

**Status: am 28.11.2026 weitgehend geloest.**

Die Quelldokumente des erzeugenden Chats liegen jetzt vor:
`00_Modelle_und_Geometrie/nachtsweep_simulationsdaten_uebersicht_original.md`
und `nachtsweep_konstanten_und_formeln.json`. Daraus ist
`04_Druckabhaengigkeit/Tabellen/ohmscher_restverlust_ueber_druck_und_frequenz.txt`
entstanden (60 Zeilen, 5 Druecke × 12 Frequenzen).

**Gegenprobe bestanden:** alle 60 `P_ohm`-Werte bei 150 W stimmen mit
Abschnitt 7 des Quelldokuments ueberein (unter 0,06 W), und die
`sigma_p`-Formel reproduziert die CSV exakt.

**Dabei aufgefallen:** die Marke „17,2 MHz" fuer 0,02 mbar in Abbildung 16
ist veraltet. Die neuen Daten geben 16 MHz, die geschlossene Form 16,33 MHz.
17,2 MHz stammt aus der EM-Reihe vom 07.11. Beim Neuplotten korrigieren,
Einzelheiten im Beiblatt zu Abbildung 16.

**Weiterhin offen:** das erzeugende Skript. Zum Neuerzeugen reicht die
Tabelle aber aus.

### B1b — Die COMSOL-Listen sind da, vier Projektdokumente fehlen noch

Das Uebersichtsdokument verwies auf Dateien, die lange nicht auf der Platte
lagen:

| Datei | laut Doku |
|---|---|
| `rfn_12_sweep_004mbar_kombinationen.txt` | **am 28.11. geliefert** |
| `rfn_14_vorlauf_em_mehrere_druecke.txt` | **am 28.11. geliefert** |
| `rfn_15_sweep_nacht_alles.txt` | **am 28.11. geliefert** |

Alle drei liegen jetzt in `00_Modelle_und_Geometrie/COMSOL_Parameterlisten/`,
dazu zwei weitere: die Sollwert-Tabelle des Nachtsweeps mit den neun
gekappten Zeilen und die aeltere 36-Kombinationen-Planungsliste.

Offen bleiben vier Projektdokumente, die laut Abschnitt 8 Ergebnisse
enthalten, die in **keiner** vorhandenen Datei stehen:

- `rfn-thermik-frequenzreihe-ergebnis` — die Frequenzreihe bei 0,02 mbar
- `rfn-hochdruck-und-neue-plots` — die Plots mit 36 Kombinationen
- `rfn-sweep-tmax-spule-plan` — die Spulentests
- `rfn-plasmaleitfaehigkeit-herleitung` — Herleitung des N2-Stossquerschnitts,
  Grundlage der Plasmabasis

> **Zu tun:** diese vier Projektdokumente aus dem Chat „RFN-Aufbau: Drücke
> und Federn" holen. Sie enthalten eigene Ergebnisse, die in keiner
> vorliegenden Datei stehen — besonders die Frequenzreihe bei 0,02 mbar,
> weil sie vermutlich erklaert, woher die 17,2-MHz-Marke in Abbildung 16
> stammt.

### B1c — Alte Fassung des Befunds (erledigt, zur Nachvollziehbarkeit)

Die drei Druckabbildungen (frueher `abb18`, `abb19`, `abb20`) existieren
ausschliesslich als PDF in `Praesentation/img/`. Gesucht wurde:

- in allen `.py`-Dateien unter `Documents/Python utilities/` — kein Treffer
- in allen neun Claude-Code-Transkripten dieses Projekts — sie werden dort
  nirgends erzeugt. Die frueheste Erwaehnung ist eine Sitzung vom 18.11.2026,
  die bereits erfolglos nach der Quelle gesucht hat
- im Dateisystem unter `Documents`, `Desktop`, `Downloads` — nur die PDFs

Sie sind offenbar ad hoc in einem Chat **ausserhalb** von Claude Code
entstanden. Gestalterisch gehoeren sie zur selben Linie (Okabe-Ito,
STIX-Schrift), tragen aber keine Fusszeile.

**Was sich rekonstruieren liess:** Die 0,02-mbar-Kurve in Abbildung 16 ist
Punkt fuer Punkt die Aluminium-Reihe aus `rfn_02` — 18,0 W bei 4 MHz,
Optimum 17,2 MHz. Damit sind `P_in` = 150 W und das neue Design mit
Aluminium-Unterring **belegt**. Die geschlossene Form hinter Abbildung 17
steht in `modellkennwerte_und_validierung.txt`.

**Was fehlt:** die Kurven fuer 0,01 und 0,04 mbar. Zu diesen beiden Druecken
gibt es keine Datendatei.

> **Zu tun:** entweder die Quelle finden (vermutlich ein Chat in der
> Claude-Weboberflaeche oder eine `.md`-Datei ausserhalb des Repos), oder die
> drei Abbildungen aus dem Nachtsweep neu rechnen — der enthaelt 0,01, 0,02,
> 0,04, 0,07 und 0,1 mbar und deckt die Fragestellung ab. Beim Neuplotten
> gleich eine Fusszeile wie bei den uebrigen Abbildungen vergeben.

### B1d — Diese Sammlung endet beim Modellstand `Spule_test_15`

**Status: am 28.11.2026 aus `ABEP_Gesamtzusammenfassung.md` praezisiert.
Korrigiert eine zu absolute Aussage, die hier vorher stand.**

Alle Abbildungen und Tabellen der Ordner 01 bis 04 stammen aus
`Spule_test_15_thermik.mph` (41-Punkt-Sweep vom 06.11., Frequenzreihe) und
dem Nachtsweep vom 18./19.11. Das war der Stand, auf dem die
Zwischenpraesentation beruhte.

**Seither ist weitergerechnet worden.** Die Gesamtzusammenfassung nennt
mindestens drei neuere Modellstaende:

| Modell | Inhalt |
|---|---|
| `Spule_test_16_sigmavak` | Konvergenztest fuer `sigma_vak` |
| `Spule_test_19_neueSpule` | Ring und Helix **v13**, dick und duenn |
| `Spule_test_21_neueFrontplatte` | `h_anb`-Sweep fuer den Koppeltest |

Der aktuelle Hauptstand ist **v13 duenn** auf `main`: Aluminium-Unterring,
Glimmerstaebe mit 0,9-mm-Steg, neu gewickelte Spule mit `R_maj` = 28,67
statt 28,6, Zeichnungssatz v14.

**Die v13-Ergebnisse liegen nur in der Zusammenfassung, nicht als Daten.**
Nachgerechnet gegen die Sammlung, Spulenmaximum bei 150 W:

| f [MHz] | v13 duenn (26.11.) | test_15 (10.11., hier) | Differenz |
|---|---|---|---|
| 2 | 442,2 °C | 445,3 °C | −3,1 K |
| 4 | 339,3 °C | 342,3 °C | −3,0 K |
| 13,56 | 265,2 °C | 267,2 °C | −2,0 K |
| 27,12 | 273,3 °C | 278,3 °C | −5,0 K |
| 40,68 | 297,6 °C | 303,2 °C | −5,6 K |

v13 ist durchgaengig 2 bis 6 K kuehler. Entsprechend steigen die
Grenzleistungen: 46,0 statt 45,5 W bei 4 MHz, 77,7 statt 76,9 W bei
13,56 MHz.

**Zur Glimmerscheibe.** Hier stand vorher, V12 sei „nie gerechnet" worden.
Das war aus der Spaltenstruktur geschlossen und geht zu weit. Richtig ist:

- In den Daten **dieser Sammlung** ist sie nicht enthalten. Traeger und
  Edelstahlring stehen dort als getrennte Temperaturspalten, V12 verschmilzt
  sie. Das bleibt ein gueltiger Beleg fuer den Stand `test_15`.
- **Gerechnet wurde sie aber sehr wohl.** Die Zusammenfassung fuehrt sie in
  der Wirkungstabelle: *„Glimmerscheibe unter der Blende — kostet nur
  0,19 K"*. Thermisch ist sie also vermessen und praktisch bedeutungslos.

Der grosse Hebel ist nicht die Scheibe, sondern die Anbindung: der Wechsel
GFK-Traeger → Alu-Unterring bringt bei 120 W −69 K an der Blende, und der
Schritt von drei auf sechs bis neun Schrauben nochmal −60 K — so viel wie
der ganze Werkstoffwechsel.

**Was weiterhin nicht im Modell ist:** die Spulenstaebe. Die
Zusammenfassung fuehrt sie unter „offen im Modell": *„Spulenstaebe aus
Glimmer und Glimmerfuesse auf der Lippe als Gebiete ergaenzen."*

> **Konsequenz fuer die Arbeit.** Die Zahlen dieser Sammlung sind nicht
> falsch, aber sie sind nicht die juengsten. Wer v13 zitieren will, braucht
> die Daten aus `Spule_test_19_neueSpule`. Wer diese Sammlung zitiert, muss
> `Spule_test_15` und Geometrie v11 dazuschreiben.

**Zu tun:** die v13-Datensaetze und den `h_anb`-Sweep des Koppeltests
holen und als Ordner 07 und 08 mit derselben Systematik anlegen.

### B2 — Die COMSOL-Modelle liegen auf einem Netzlaufwerk

**Status: am 28.11.2026 geklaert.**

Unter `C:\Users\kw` existiert keine einzige `.mph`-Datei. `rfn-index.md`
nennt den Ort:

    Y:\Zwischenspeicher\Konrad\COMSOL-ABEP\

Dort liegen laut Index auch die Auswertungsskripte `rfn_vakuumgebiet.py`,
`rfn_vakuumgebiet2.py`, `rfn_sensitivitaet.py`, `rfn_gfk_variantentest.py`
sowie `rfn_parameter_v9.txt` und `gefaess_polygon_v4_kragen.txt`.

Das Laufwerk `Y:` war beim Anlegen dieser Sammlung **nicht gemountet**, der
Inhalt ist also ungeprueft. Die Modellstaende laut Index:

| Datei | Stand |
|---|---|
| `Spule_test_6.mph` | Version 6, Spule und Glas, 30.09. |
| `Spule_test_7c.mph` | Version 7, plus Blende und GFK-Unterlegring |
| `Spule_test_8.mph` | identisch zu 7c, Basis der Sensitivitaetsstudie |
| `Spule_test_9.mph` | Produktionsstand, R_air 300, Kragen eingebaut |
| `Spule_test_9b.mph` | Blende auf Impedanzrandbedingung, Validierungsbeleg |
| `Spule_test_9_kragen.mph` | Sicherungskopie des Kragenstands |

Dazu aus spaeteren Dokumenten `Spule_test_10.mph` (Ausgangsmodell v11) und
`Spule_test_15_thermik.mph` (Arbeitsmodell). Insgesamt also mindestens acht
Modellstaende, von denen in dieser Sammlung nur drei vorkommen.

### B3 — Abbildungen 19 bis 21 gibt es nur im Vortragsstil

`nu_m_plots.py` kennt keinen zweiten Stil; seine Schriftgroessen entsprechen
fest der Variante "vortrag". Fuer die Arbeit waeren sie zu gross.

> **Zu tun:** `nu_m_plots.py` um eine schmale Variante erweitern, am besten
> analog zum `STIL`-Dictionary in `RFN_plot_results.py`.

### B4 — Keine Ergebnistabelle zur LXCat-Analytik

`nu_m` und `f_opt` je Datensatz werden gerechnet und direkt geplottet, aber
nie als Datei geschrieben. Die Zahlen hinter den Abbildungen 19 bis 21 sind
damit nur aus den Bildern ablesbar.

> **Zu tun:** `nu_m_plots.py` die Zwischenergebnisse als `.txt`
> herausschreiben lassen, mit Kommentarkopf wie bei den `rfn_*.txt`.

---

## C. Benennungen, die aufgeraeumt gehoeren

### C1 — "Weg B" steht noch in der Fusszeile von Abbildung 15

**Fundstelle:** `RFN_plot_results.py:158`, `K_WEGB = "Weg B"`, benutzt in
Zeile 898 in `abb16_betriebskarte_farbfeld()`.

"Weg B" ist dasselbe wie "neues Design, Aluminium-Unterring". Der Begriff
stammt aus einer frueheren Variantenbenennung. In den Datendateien ist er
bereits durchgaengig ersetzt — alte Fassungen der Koepfe lauteten noch
"Variante mit Aluminium-Unterring (Weg B)" und
"Alle Zeilen in Weg-B-Konfiguration".

Uebersehen wurde die eine Stelle im Plotskript. Dort steht `K_WEGB`
**neben** `K_NEU`, die Fusszeile nennt die Konfiguration also doppelt,
einmal klar und einmal kryptisch.

Eine Definition von "Weg B" in reinem Chattext findet sich in keiner
Claude-Code-Sitzung; der Begriff wurde ausserhalb eingefuehrt. Die alten
Dateikoepfe loesen ihn aber eindeutig auf.

> **Zu tun:** `K_WEGB` in `RFN_plot_results.py` ersatzlos streichen und die
> Abbildung neu erzeugen. `K_NEU` steht ohnehin schon in derselben Zeile.

### C2 — Lueckenhafte alte Nummerierung

Die alte Reihe hatte keine `abb12` (Grenzleistung Weichlot, vom Plotskript
mit einer Begruendung entfernt, die laut C3 nicht belegt ist) und keine
`abb17`. Die neue
Nummerierung 01 bis 21 ist durchgehend. Der alte Name steht in jedem
Beiblatt unter "Frueherer Dateiname".

### C3 — Widerspruch: gilt das 183-Grad-Kriterium noch?

**Status: offen. Am 07.12.2026 als Widerspruch erkannt; diese Liste hatte
vorher selbst die falsche Seite behauptet.**

Drei Quellen, zwei Aussagen:

| Quelle | Datum | Aussage |
|---|---|---|
| `RFN_plot_results.py`, Zeile 1063 | undatiert | „abb12 entfaellt: die Spulenenden werden hartgeloetet, das 183-Grad-Kriterium gilt nicht mehr" |
| `rfn-thermik-frequenzreihe-ergebnis.md` | 10.11.2026 | „Entweder bekommt die Spule einen Waermepfad, oder die Verbindung muss anders ausgefuehrt werden, hartgeloetet, gecrimpt oder geschweisst" — also eine **Forderung**, keine Loesung |
| `ABEP_Gesamtzusammenfassung.md`, *Offen an der Hardware* | 28.11.2026 | „[ ] Verbindung an den Spulenenden: hartloeten, crimpen oder schweissen statt Weichlot" — **leere Checkbox** |

Dazu rechnet die Gesamtzusammenfassung die v13-Grenzleistungen vom 26.11.
ausdruecklich gegen 183 Grad C: *„das Weichlot an den Spulenenden
(Sn60Pb40, 183 Grad C) begrenzt die Leistung auf rund 46 W bei 4 MHz und
78 W bei 13,56 MHz."*

> **Nach der Regel der Gesamtzusammenfassung — bei Widersprüchen gilt das
> juengere Dokument — ist die Hartloetung ein Vorschlag und keine
> getroffene Entscheidung.** Der Kommentar im Plotskript nimmt etwas
> vorweg, das nicht belegt ist.

**Diese Liste hat den Fehler mitgetragen.** An vier Stellen stand, das
Kriterium sei hinfaellig und die Grenzleistungstabelle nur noch Archiv.
Beides ist am 07.12.2026 zurueckgenommen worden. Die Tabelle
`grenzleistung_weichlot_183C.txt` ist **nicht** Archiv, sondern weiterhin
die Grundlage der wichtigsten Betriebszahl der Arbeit.

**Zu tun:** Klaeren, wie die Spulenenden tatsaechlich ausgefuehrt werden.
Davon haengt ab, ob die Grenzleistungen von 46 und 78 W gelten oder durch
ein anderes Kriterium ersetzt werden muessen. Danach den irrefuehrenden
Kommentar in `RFN_plot_results.py` berichtigen.

### C4 — Die 183-Grad-Linie in Abbildung 08

Solange C3 offen ist, bleibt die gestrichelte Linie richtig. Faellt die
Entscheidung fuer Hartloetung, braucht sie eine neue Beschriftung oder ein
anderes Kriterium.

---

## D. Was nach dieser Sortierung redundant ist

Es wurde **nur kopiert**, nichts geloescht oder verschoben. Diese Dubletten
bestehen jetzt und koennten in einem zweiten Schritt aufgeloest werden:

| Datei | Dublette zu | Anmerkung |
|---|---|---|
| `Praesentation/img/abb01…abb15*.pdf` | `Ergebnisse/*/Abbildungen_Arbeit/*.pdf` | wird von `slides.tex` eingebunden, **nicht einfach loeschen** |
| `Praesentation/img/abb_A/B/C*.pdf` | `Ergebnisse/05_*/Abbildungen_Vortrag/` | dito, `slides.tex` |
| `Praesentation/img/temperatur.png`, `verlustdichte.png` | `COMSOL/temperatur_2026…png`, `verlustdichte_2026…png` | identischer Inhalt, nur umbenannt; beide veraltet |
| `COMSOL/*.md`, `rfn_parameter_v11.txt` | `Ergebnisse/00_Modelle_und_Geometrie/` | Originale |
| `…/RFN_plot_results/abbildungen{,_vortrag}/` | `Ergebnisse/*/Abbildungen_*/` | Arbeitsausgabe des Plotters, wird bei jedem Lauf ueberschrieben |

> **Entscheidung steht aus:** soll `Ergebnisse/` die einzige Quelle werden?
> Dann muessten die `\includegraphics`-Pfade in `Praesentation/slides.tex`
> und `slides_minimal.tex` auf die neuen Namen umgebogen werden (23
> Fundstellen). Solange das nicht geschieht, gilt: **Plotterausgabe ist die
> Quelle, `Ergebnisse/` ist der dokumentierte Stand vom 25.11.2026.** Nach
> einem neuen Plotterlauf muessen die Kopien hier nachgezogen werden.
