# Belegkonvention und Quellenregister

Diese Sammlung ist Zuarbeit für eine wissenschaftliche Arbeit. Jede Zahl und
jede Aussage muss auf eine benannte Quelle zurückführbar sein, oder als
unbelegt gekennzeichnet sein.

Angelegt am 07.12.2026, nachdem ein Durchgang ergeben hat, dass die
Beiblätter zwar ihre Datenquelle nannten, aber nicht trennten, was aus einem
Dokument, was aus dem Quelltext, was aus einer eigenen Rechnung und was aus
allgemeinem Lehrbuchwissen stammte.

---

## Die fünf Quellenklassen

| Klasse | Was | Belastbarkeit |
|---|---|---|
| **Rohdaten** | die `.txt`- und `.csv`-Dateien in den `Tabellen/`-Ordnern, samt ihrer Kommentarköpfe | höchste. Direkter COMSOL-Export oder daraus abgeleitet |
| **Quelltext** | `RFN_plot_results.py`, `nu_m_plots.py`, `nu_m_maxwell.py`, `lxcat_parse.py` | hoch für die Frage, **was** geplottet wurde: Achsen, Farben, Kurvenauswahl, Fußzeilen stehen dort wörtlich |
| **Projektdokument** | die sieben Dateien in `00_Modelle_und_Geometrie/Projektdokumente/` und die `ABEP_Gesamtzusammenfassung.md` | hoch. Enthalten Herleitungen, Validierungen und Einordnungen |
| **Eigene Rechnung** | Ableitungen, die in dieser Sitzung entstanden sind | nachvollziehbar, aber ungeprüft von Dritten. Eingangsgrößen werden jeweils genannt |
| **Abgelesen** | aus einem Bild entnommen, weil kein Quelltext existiert | schwächste. Betrifft nur die Abbildungen 16 bis 18 |

Was in keine dieser Klassen fällt, ist **unbelegt** und als solches zu
kennzeichnen. Die offene Liste steht unten.

---

## Was jedes Beiblatt belegt

Jedes der 21 Abbildungs-Beiblätter trägt seit dem 07.12.2026 einen
Abschnitt **Belege** mit vier Zeilen:

- **Zahlenwerte** — welche Datendatei und welche Spalte
- **Achsen, Farben, Kurvenauswahl** — welche Skriptfunktion, oder der
  ausdrückliche Vermerk, dass aus dem PDF abgelesen wurde
- **Einordnung und Randbedingungen** — welches Projektdokument
- **Eigene Rechnung** — was ich selbst gerechnet habe, oder „keine"

---

## Eigene Rechnungen in dieser Sammlung

Vollständige Liste. Alle sind reproduzierbar, keine ist von Dritten geprüft.

| Rechnung | Eingang | Ergebnis | Steht in |
|---|---|---|---|
| `P_ohm`-Tabelle über Druck und Frequenz | `nachtsweep_druckvariation_interpoliert_75_150W.csv` | 60 Zeilen, `P_ohm` = (1−η)·`P_ziel` | `04_Druckabhaengigkeit/Tabellen/` |
| Gegenprobe dieser Tabelle | Abschnitt 7 des Übersichtsdokuments | alle 60 Werte unter 0,06 W Abweichung | Befund B1 |
| `sigma_p`-Formel gegen die Rohdaten | `nu` = 453,74·p, `sigma_DC` = 3,4604/p | 144,87 S/m bei 0,02 mbar und 4 MHz, exakt | Beiblatt 15 |
| `f_opt` ≈ 1,8·`nu` für drei Drücke | dieselben Konstanten | 8,17 / 16,33 / 32,67 MHz | Beiblatt 17, Befund B1 |
| Abgleich der acht `R_Cu`-Werte | `rfn-sweep41-befund.md` gegen `leistungsbilanz_sweep_33_punkte.txt` | Abweichung unter 4e-5 Ω | Beiblatt 06 |
| Spulenminimum nachgerechnet | `bauteiltemperaturen_sweep_33_punkte.txt` | 267,2 °C bei 13,56 MHz | Beiblatt 11 |
| η-Abgleich Dokument gegen Nachtsweep | `rfn-sweep41-befund.md` gegen die interpolierte CSV | −0,00007 bei 13,56 MHz, −0,0014 bei 27,12 MHz | `PROJEKTDOKUMENTE_ABEP.md` |
| `sigma_DC` und `nu` gegen den Drude-Fit | `rfn-plasmaleitfaehigkeit-herleitung.md` | 0,6 % und 1,1 % Abweichung | `PROJEKTDOKUMENTE_ABEP.md` |
| v13 gegen test_15 | `ABEP_Gesamtzusammenfassung.md` gegen `bauteiltemperaturen_sweep_33_punkte.txt` | v13 ist 2 bis 6 K kühler | Befund B1d |
| Nachweis, dass diese Sammlung nicht V12 ist | Spaltenlisten beider Datensätze gegen `rfn-comsol-v12-unterring.md` | `Traeger` und `Edelstahlring` stehen getrennt | Befund B1d, Modell C |
| Federrate aus der Geometrie | `d` 0,8, `Dm` 6,2, `n_a` 3,25, G 70 000 N/mm² | 4,63 N/mm, 13,65 N bei 2,95 mm Weg | Ordner 06 |
| Achsenausdehnung der Feder-STEPs | 8733 bzw. 7581 Stützpunkte | 8,28 mm frei, 5,39 mm eingebaut | Ordner 06 |

---

## Was weiterhin unbelegt ist

Ehrliche Liste. Diese Angaben stehen in der Sammlung, ohne dass ich sie auf
eine Quelle zurückführen kann.

### U1 — Die O-Ring-Pressungsrechnung stammt aus einem Chatverlauf

`06_Federn_und_Dichtung/LIESMICH_federn_und_dichtung.md`, Abschnitt
Dichtpressung. Die Zahlen (22,6 % mittig, 18,9 bis 26,3 % bei Anlage,
Rückrechnung auf Glas Ø61,9 bis 62,1) stammen aus der Claude-Code-Sitzung
„RFN-Aufbau Präsentation" vom 22.11.2026. Es gibt **keine Datendatei und
kein Projektdokument** dazu.

Nachvollziehbar ist nur die Geometrie, weil sie aus der STEP des Unterrings
vermessen wurde. Die Pressungsgrenzen selbst (15 bis 30 Prozent als
brauchbares Fenster, Extrusion ab etwa 50 bar) sind **Erfahrungswerte für
Elastomerdichtungen ohne benannte Quelle**.

> **Für die Arbeit:** Diese Zahlen brauchen eine Norm oder ein Datenblatt.
> ISO 3601 regelt O-Ring-Nuten; der Index nennt sie bereits im Zusammenhang
> mit der alten Dichtstelle (`rfn-geometrie-cad.md`, hier nicht vorhanden).
> Ohne solchen Beleg gehören sie nicht in den Fließtext.

### U2 — Werkstoffgrenzen ohne Datenblatt

Verstreut in den Beiblättern: Glasübergangstemperatur von Epoxid-GFK 120
bis 140 °C, Verfärbung ab etwa 180 °C, Schmelzpunkt Sn60Pb40 183 °C,
PEEK-Tg 143 °C, FKM etwa 150 °C, FFKM 260 °C, Glimmer etwa 500 °C.

Belegt sind sie **nur dadurch, dass sie in den Projektdokumenten und in der
Gesamtzusammenfassung stehen** — dort aber ebenfalls ohne Quelle.

> **Für die Arbeit:** Der Bericht unter
> `C:\Users\kw\Documents\Spezialisierungsmodul\` hat dafür bereits eine
> belegte Tabelle mit Literaturstellen in `references.bib`
> (`tab:material-temperature-limits` in `chapters/02_fundamentals.tex`,
> angelegt am 27.11.2026). **Die ist die Quelle, nicht diese Sammlung.**

### U3 — Der Schubmodul der Feder

**Nachtrag 11.12.2026:** Kapitel 4 des Spezialisierungsmodul-Berichts
rechnet mit `G` = 71,7 GPa und erhält damit `R` = 4,74 N/mm statt meiner
4,63. Der genauere Wert ist seiner; belegt ist er dort allerdings auch
nicht. Siehe `../BERICHT_KAPITEL4_PRUEFUNG.md`, Abschnitt 3.2.

Korrigiert am 07.12.2026. Vorher stand im Ordner 06 die Behauptung, die
Federkraft sei nicht berechenbar, dazu Schubmoduln aus allgemeinem Wissen.
Inzwischen liegen Werkstoff und Windungszahl belegt vor; der Schubmodul von
rund 70 000 N/mm² für 1.4310 bleibt aber ein **Tabellenwert ohne benannte
Quelle** und dient nur der Gegenprobe, nicht der Auslegung.

### U4 — Aussagen über Zweck und Absicht

Einzelne Sätze ordneten Ergebnisse einem Verwendungszweck zu, ohne Beleg
(etwa, wofür die Induktivität gebraucht wird). Am 07.12.2026 durchgesehen
und entweder belegt oder entfernt.

---

## Grenzen dieser Sammlung als Quelle

Die Sammlung ist **Zuarbeit, keine zitierfähige Quelle**. Für die Arbeit
gilt:

1. Zitiert wird das Projektdokument oder die Datendatei, nicht das
   Beiblatt.
2. Die Daten hier sind der Stand `Spule_test_15`, Geometrie v11. Der
   aktuelle Rechenstand ist v13 dünn, siehe Befund B1d.
3. Was hier als „eigene Rechnung" steht, ist von niemandem gegengeprüft.
