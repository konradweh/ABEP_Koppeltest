# Ergebnisse der RFN-Simulationen

Gesammelte Abbildungen und Tabellen aus den COMSOL-Rechnungen zum
RF-Neutralisator, Masterarbeit Konrad Wehkamp (PTRA, JLU Giessen / THM).
Angelegt am 25.11.2026.

**Zweck dieses Ordners.** Vorher lagen dieselben Abbildungen an bis zu drei
Stellen, teils nur als PDF, teils nur als PNG, und zu welchen Parametern und
welchem Modell sie gehoeren, stand verstreut in Dateikoepfen, im
Plotterquelltext und in Chatverlaeufen. Hier liegt zu **jeder** Abbildung
und **jeder** Tabelle ein Beiblatt, das alle noetigen Angaben enthaelt, ohne
dass man anderswo nachschlagen muss.


> ## ⚠ Stand dieser Sammlung
>
> Die Daten hier stammen aus **`Spule_test_15_thermik.mph`**, Geometrie
> **v11**, Laeufe vom 06. bis 19.11.2026. Das ist **nicht** der juengste
> Rechenstand.
>
> Der aktuelle Hauptstand ist **v13 duenn** (`Spule_test_19_neueSpule`) mit
> neu gewickelter Spule, Glimmerstaeben und Alu-Unterring; dazu gibt es
> einen `h_anb`-Sweep fuer den Koppeltest (`Spule_test_21`). Diese
> Ergebnisse liegen **nur** in
> [`00_Modelle_und_Geometrie/ABEP_Gesamtzusammenfassung.md`](00_Modelle_und_Geometrie/ABEP_Gesamtzusammenfassung.md),
> nicht als Datensatz.
>
> v13 liegt durchgaengig 2 bis 6 K unter den Zahlen dieser Sammlung.
> Einzelheiten in Befund B1d.

---

## Zuerst lesen

| Datei | Warum |
|---|---|
| [`00_Modelle_und_Geometrie/ABEP_Gesamtzusammenfassung.md`](00_Modelle_und_Geometrie/ABEP_Gesamtzusammenfassung.md) | **Der Gesamtueberblick ueber das ganze Projekt**, Stand 28.11.2026: Zeitachse, Konstruktion, COMSOL, Aufhaengung, offene Punkte. Reicht weiter als diese Sammlung. |
| [`BELEGE.md`](BELEGE.md) | **Belegkonvention und Quellenregister.** Welche Quellenklassen es gibt, was eigene Rechnung ist, und was weiterhin unbelegt bleibt. |
| [`BEFUNDE_UND_OFFENE_PUNKTE.md`](BEFUNDE_UND_OFFENE_PUNKTE.md) | Fallstricke, Luecken und was noch zu tun ist. **Vor** jeder Weiterverwendung lesen. |
| [`WAS_NEU_RECHNEN.md`](WAS_NEU_RECHNEN.md) | Was mit v13 neu gerechnet werden muss, was uebertragbar bleibt und was gar nicht geometrieabhaengig ist |
| [`00_Modelle_und_Geometrie/LIESMICH_modelle.md`](00_Modelle_und_Geometrie/LIESMICH_modelle.md) | Welche Modelle, welche Geometrie, welche Annahmen, die Leistungskette |
| [`00_Modelle_und_Geometrie/COMSOL_Parameterlisten/LIESMICH_parameterlisten.md`](00_Modelle_und_Geometrie/COMSOL_Parameterlisten/LIESMICH_parameterlisten.md) | Die Rechenanweisungen: welcher Lauf mit welchen Kombinationen gefahren wurde |
| [`00_Modelle_und_Geometrie/PROJEKTDOKUMENTE_ABEP.md`](00_Modelle_und_Geometrie/PROJEKTDOKUMENTE_ABEP.md) | Lesefuehrer zu den fuenf Projektdokumenten aus dem Claude-Projekt „ABEP" — Validierung, Annahmen-Audit, Plasmaherleitung. Volltexte in `Projektdokumente/` |

---

## Aufbau

Sechs Themenordner plus Modelldoku und Archiv. In den Ordnern 01 bis 05:

```
<Themenordner>/
├── NN_<sprechender name>.md          Beiblatt je Abbildung
├── Abbildungen_Arbeit/               PNG + PDF, schmal, kleine Schrift
│   └── NN_<sprechender name>.png/.pdf
├── Abbildungen_Vortrag/              PNG + PDF, breit, grosse Schrift
│   └── NN_<sprechender name>.png/.pdf
└── Tabellen/
    ├── LIESMICH_tabellen.md          beschreibt alle Tabellen des Ordners
    └── <sprechender name>.txt/.csv
```

Die beiden Bildvarianten sind inhaltlich identisch und nur anders gesetzt.
"Arbeit" ist fuer den Fliesstext gedacht, "Vortrag" fuer 16:9-Folien, wo eine
Abbildung im Arbeitsformat auf rund 60 Prozent herunterskaliert wird und ihre
8-pt-Schrift bei unlesbaren 5 pt landete.

---

## Alle Abbildungen auf einen Blick

Die Nummerierung ist **neu** und thematisch sortiert. Die alten
`abbNN`-Namen aus den Zwischenpraesentationen stehen daneben, weil sie in
`Praesentation/slides.tex` und `slides_minimal.tex` noch benutzt werden.

### 01 — EM-Kopplung und Verluste

Alle aus der elektromagnetischen Feldloesung, Geometrie v11, Luft bei
0,02 mbar.

| Nr | Abbildung | frueher | Datenquelle |
|---|---|---|---|
| 01 | Kopplungsgrad ueber der Frequenz, Edelstahl gegen Aluminium | `abb01` | EM-Frequenzreihen |
| 02 | Ohmscher Restverlust ueber der Frequenz bei 150 W | `abb02` | EM-Frequenzreihen |
| 03 | Spulenstrom ueber der Frequenz bei 150 W | `abb03` | EM-Frequenzreihen |
| 04 | Spuleninduktivitaet ueber der Frequenz | `abb04` | EM-Reihe Edelstahl |
| 05 | Metallverlust nach Bauteil bei 4 MHz | `abb05` | Verlustaufteilung |
| 06 | Spulenwiderstand und Skineffekt-Exponent | `abb09` | Sweep, 33 Punkte |
| 07 | Plasma- und Metallwiderstand ueber der Frequenz | `abb13` | Sweep, 33 Punkte |

### 02 — Thermik am Betriebspunkt 4 MHz / 150 W

| Nr | Abbildung | frueher | Datenquelle |
|---|---|---|---|
| 08 | Bauteiltemperaturen bei 4 MHz und 150 W | `abb06` | Sweepzeile |
| 09 | Energiebilanz des Thermikmodells | `abb07` | Energiebilanz |

### 03 — Thermik-Sweep und Betriebskarten

| Nr | Abbildung | frueher | Datenquelle |
|---|---|---|---|
| 10 | Spulenstrom ueber der Eingangsleistung, fuenf Frequenzen | `abb08` | Leistungsleiter |
| 11 | Bauteiltemperaturen ueber der Frequenz bei 150 W | `abb10` | Sweep, 33 Punkte |
| 12 | Spulentemperatur ueber dem Spulenstrom | `abb11` | Sweep, 33 Punkte |
| 13 | Betriebskarte als Kurvenschar | `abb14` | Sweep, 33 Punkte |
| 14 | Spulentemperatur bei geregelter Plasmaleistung | `abb15` | abgeleitet |
| 15 | Betriebskarte als Farbfeld | `abb16` | Nachtsweep, 136 Punkte |

> Abbildung 15 ist die einzige, die den **Druck mitfaehrt**. Sie hat
> eigene Fallstricke, siehe ihr Beiblatt.

### 04 — Druckabhaengigkeit

> **Datengrundlage seit 28.11.2026 vorhanden**, erzeugendes Skript weiterhin
> nicht. Nur PDF, PNG daraus gerendert. Die Marke „17,2 MHz" in Abbildung 16
> ist veraltet (richtig: 16 MHz) — siehe ihr Beiblatt.

| Nr | Abbildung | frueher | Datenquelle |
|---|---|---|---|
| 16 | Ohmscher Restverlust ueber der Frequenz, drei Druecke | `abb18` | Druck-Frequenz-Tabelle |
| 17 | Optimale Frequenz ueber dem Druck | `abb19` | Druck-Frequenz-Tabelle |
| 18 | Ohmscher Restverlust ueber dem Druck, ISM-Frequenzen | `abb20` | Druck-Frequenz-Tabelle |

### 05 — Analytik: Stossfrequenz und Optimum

Eigene Python-Rechnung auf LXCat-Literaturdaten, **kein COMSOL**.

| Nr | Abbildung | frueher | Datenquelle |
|---|---|---|---|
| 19 | Impulsuebertragungsquerschnitte N2 und O2 | `abb_A` | LXCat-Export |
| 20 | Guetekurve ueber der Frequenz | `abb_B` | LXCat-Export |
| 21 | Optimale Frequenz je Querschnittsdatensatz | `abb_C` | LXCat-Export |

### 06 — Federn und Dichtung

Mechanik statt Feldrechnung: CAD der Druckfeder und die analytische
Dichtpressung des O-Rings. Keine Abbildungen, keine Struktur-FEM.
Siehe `06_Federn_und_Dichtung/LIESMICH_federn_und_dichtung.md`.

### 99 — Veraltet

Direkte COMSOL-Bildschirmexporte vom 30.09.2026, Geometrie **vor** v11 und
vor der Loeserreparatur. Siehe `99_Veraltet_vor_Geometrie_v11/`.

---

## Woher die Dateien stammen

Dies sind **Kopien**. Die Originale liegen weiterhin an ihrem Platz und sind
unveraendert; `Praesentation/slides.tex` baut unberuehrt weiter.

| Herkunft | Was von dort kommt |
|---|---|
| `Documents/Python utilities/RFN_plot_results/` (ausserhalb des Repos) | Abbildungen 01–15 in beiden Stilen, elf `rfn_*.txt`, zwei `rfn_16_*.csv` |
| `Documents/Python utilities/LXCat/` (ausserhalb des Repos) | Abbildungen 19–21, LXCat-Rohexport |
| `Praesentation/img/` (im Repo) | Abbildungen 16–18, Detailbild Verlustdichte |
| `COMSOL/` (im Repo) | Geometrie- und Parameterdoku, die veralteten Feldbilder |
| Chat „RFN-Aufbau: Drücke und Federn" (28.11.2026) | Konstanten und Formeln des Nachtsweeps, die fuenf COMSOL-Parameterlisten, die beiden Feder-STEPs |

### Die erzeugenden Skripte liegen nicht im Repo

| Skript | Ort | Erzeugt |
|---|---|---|
| `RFN_plot_results.py` | `Documents/Python utilities/RFN_plot_results/` | Abbildungen 01–15 |
| `nu_m_plots.py` | `Documents/Python utilities/LXCat/` | Abbildungen 19–21 |
| — | — | Abbildungen 16–18: **kein Skript bekannt** |

Beide laufen mit
`C:\Users\kw\Documents\Python utilities\.venv\Scripts\python.exe`
(matplotlib 3.11, numpy 2.5). Das globale Python 3.14 hat kein matplotlib.
Die Datendateien muessen im selben Ordner wie das jeweilige Skript liegen.

Aufruf des Hauptplotters:

```
python RFN_plot_results.py --stil arbeit      # nach ./abbildungen
python RFN_plot_results.py --stil vortrag     # nach ./abbildungen_vortrag
```

---

## Gestaltungsregeln der Abbildungen

Damit neue Abbildungen zu den vorhandenen passen:

- **Okabe-Ito-Palette** fuer Kurven, auf Farbfehlsichtigkeit geprueft. Die
  Reihenfolge ist fest, eine Kurve behaelt ihre Farbe auch dann, wenn eine
  andere wegfaellt.
- Fuer Temperaturfelder eine **sequenzielle Rampe**, hell nach dunkel, kein
  Regenbogen. Die Helligkeit faellt monoton, damit die Ordnung auch im
  Schwarzweissdruck und bei Farbfehlsichtigkeit lesbar bleibt.
- **STIX-Serifenschrift**, Formelzeichen als Mathtext, Einheit aufrecht in
  eckigen Klammern.
- **Nie mehr als eine y-Achse** pro Bild.
- **Legende ueber dem Diagramm**, damit sie nie in den Kurven liegt.
- Jede Abbildung traegt ihre festgehaltenen Parameter als graue **Fusszeile**
  unter dem Bild. Aufgenommen wird nur, wovon das Ergebnis wirklich abhaengt;
  wo eine Groesse ohne Einfluss ist, sagt die Zeile das ausdruecklich, statt
  sie zu verschweigen.
- Zahlen in der Fusszeile werden **aus den Daten gelesen, nicht eingetippt**,
  damit nach dem naechsten Lauf kein veralteter Wert unter dem Bild steht.
