# Federn und Dichtung

Dieser Ordner sammelt die mechanische Seite: die Druckfeder der
Glasanpressung und die Dichtpressung des radialen O-Rings. Beides gehoert
**nicht** zur COMSOL-Thermik, sondern zu Konstruktion und Abdichtung.

> **Anderer Charakter als die Ordner 01 bis 05.** Dort liegen
> Feldrechnungen mit Datentabellen. Hier liegen CAD-Geometrie und
> analytische Rechnungen. Es gibt **keine Struktur-FEM** zu diesen Fragen —
> weder von Mises noch Kontaktanalyse, in keinem Dokument und keinem Chat.

---

## Die Druckfeder der Glasanpressung

### Dateien

| Datei | Was |
|---|---|
| `CAD/druckfeder_frei_d0.8_Dm6.2_L7.95.step` | Feder in **freier** Laenge |
| `CAD/druckfeder_eingebaut_L5.0.step` | Feder im **eingebauten** Zustand |

Beide erzeugt am **15.11.2026** (13:35 und 13:44 Uhr) mit dem
Open-CASCADE-STEP-Prozessor 7.9, Schema AUTOMOTIVE_DESIGN. Es sind also
erzeugte Modelle, keine Herstellerdaten.

### Kennwerte

| Groesse | Wert | Quelle |
|---|---|---|
| Drahtdurchmesser `d` | 0,8 mm | Dateiname |
| mittlerer Windungsdurchmesser `Dm` | 6,2 mm | Dateiname |
| freie Laenge `L0` | 7,95 mm | Dateiname |
| eingebaute Laenge `L1` | 5,0 mm | Dateiname |
| **Federweg im Einbau** | **2,95 mm** | `L0` − `L1` |

Nachgemessen an der Geometrie (8733 bzw. 7581 Stuetzpunkte, Ausdehnung
laengs der Achse): **8,28 mm** frei und **5,39 mm** eingebaut. Das passt zu
den Namen `L7.95` und `L5.0`, liegt aber jeweils rund 0,33 bis 0,39 mm
darueber — plausibel, weil die aeussersten Drahtquerschnitte ueber die
nominelle Federlaenge hinausragen.

Die Querschnittsmasse lassen sich hier **nicht** sauber nachmessen: die
STEP-Punkte liegen in lokalen Koordinatensystemen der Sweep-Flaechen, und
ohne richtigen STEP-Kern kommen dabei falsche Radien heraus. Fuer `d` und
`Dm` gilt deshalb der Dateiname.

### Was fehlt, um die Federkraft zu bestimmen

**Die Kraft ist aus diesen Dateien nicht berechenbar.** Es fehlen zwei
Angaben:

1. die **Zahl der federnden Windungen** `n_a` — aus der Geometrie nicht
   zuverlaessig auszaehlbar
2. der **Werkstoff**, also der Schubmodul `G` (Federstahl rund
   81 500 N/mm², nichtrostend 1.4310 rund 70 000 N/mm²)

Mit beiden waere es die uebliche Beziehung

    R = G · d⁴ / (8 · Dm³ · n_a)        Federrate
    F = R · (L0 − L1)                   Kraft im Einbau, hier mit 2,95 mm

Sobald `n_a` und der Werkstoff feststehen, traegt sich das hier nach. Ohne
sie waere jede Zahl geraten.

### Wozu die Feder dient

Aus der Folie *Glasanpressung mit Federschraube*
(`Praesentation/rfn_neu_bilder.tex`):

- Feder im GFK-Ring, definierte Anpresskraft durch eine Schraube in den
  Unterring
- eine **Huelse begrenzt den Federweg**, dadurch ist der Anpressdruck
  unabhaengig vom Anzugsmoment
- ein einziger Anschlag, sonst feste Verbindungen
- Festigkeit der GFK-Lippe ausreichend, Rundung gegen Entlaminieren

Die Huelse ist der Grund, warum die eingebaute Laenge mit 5,0 mm ueberhaupt
eine feste Zahl ist.

---

## Dichtpressung des radialen O-Rings

Analytische Rechnung vom **22.11.2026**, entstanden in der Sitzung
„RFN-Aufbau Praesentation". Keine Simulation, sondern Geometrie plus
Erfahrungswerte fuer Elastomerdichtungen. Es gibt **keine Datendatei** dazu;
die Zahlen stammen aus dem Chatverlauf und aus Vermessungen der STEP des
Unterrings.

### Randbedingungen

| Groesse | Wert |
|---|---|
| O-Ring | 61,5 × 2,65, FFKM |
| Nut | Ø66,1, Tiefe 3,6 mm |
| Glasdurchmesser | **nicht gemessen**, Rueckrechnung ergibt Ø61,9 bis 62,1 |
| Druckdifferenz | 0,01…0,1 mbar innen gegen rund 1e-6 mbar aussen |

### Vermessung der Unterring-STEP

Achse `y`, Nullpunkt am Taschenboden. **Vorher:**

| von … bis (mm) | Durchmesser |
|---|---|
| 0 … 2,15 | Ø72,6 — Tasche fuer Blende und Klemmring |
| 2,15 … 6,0 | Ø62,2 H9 |
| 6,0 … 7,2 | Ø62,6 H11 |
| 7,2 … 10,8 | Ø66,1 — Nut |
| 10,8 … 11,5 | Ø62,6 H11 |

**Nachher**, nach der Aenderung vom 22.11.: Bohrung durchgehend Ø62,2 H9
von y 2,15 bis 11,5, die beiden Ø62,6-Absaetze entfallen. Nut, Tasche und
Aussenmasse unveraendert. Die Nuttiefe gegenueber der Bohrung waechst von
1,75 auf 1,95 mm.

### Ergebnisse

Pressung mit Glas Ø62,0:

| Fall | Pressung |
|---|---|
| mittig | 22,6 % |
| an einer Seite anliegend, Bohrung Ø62,2 | 18,9 … 26,3 % |
| an einer Seite anliegend, Bohrung Ø62,6 | 11,3 … 33,9 % |

Die 11,3 Prozent auf der weiten Seite sind fuer eine statische
Vakuumdichtung knapp, die 33,9 Prozent auf der Gegenseite liegen oberhalb
des ueblichen Maximums. **Das ist die Begruendung fuer die Aenderung auf
einen durchgehenden Durchmesser.**

Nach der Aenderung, Bohrung Ø62,2 H9: nominell 22,6 %, ungünstigster Fall
17,5 … 27,8 % bei Glas Ø62,0 — bei Glas Ø61,9 dagegen nur noch
13,7 … 29,6 %.

**Empfindlichkeit:** `D_max` ≤ 2·`d_Glas` − 61,6. Eine Unsicherheit von
0,1 mm am Glas verschiebt die zulaessige Bohrung um 0,2 mm.

### Warum die Bohrung ueberhaupt eine Aufgabe hat

Die Druckdifferenz von rund 1e-4 bar erledigt das Extrusionsargument:
Extrusion einer 2,65er FFKM-Schnur wird erst ab etwa 50 bar zum Thema,
selbst der Flut-Transient mit bis zu 1 bar liegt vier Groessenordnungen
darunter. Der Spalt ist dafuer also gleichgueltig.

Die Bohrung **zentriert nicht das Glas, sie begrenzt die Exzentrizitaet**,
damit die Dichtpressung im Fenster bleibt. Der O-Ring zentriert sich zwar
selbst, aber seine Rueckstellkraft ist klein — eine nicht ganz
rotationssymmetrisch angreifende Federkraft von oben, die Handhabung beim
Zusammenbau oder der Transport reichen, um ihn aus der Mitte zu schieben.

### Offene Punkte

1. **Der Glasdurchmesser ist nie gemessen worden.** Daran haengt, ob
   Ø62,2 H9 die Pressung sauber im Fenster haelt. Einmal Messschieber, und
   die Frage ist erledigt.
2. **Der Zeichnungssatz widersprach der STEP.** `RFN_Zeichnungssatz.pdf` vom
   20.11. fuehrte Ø62,6 noch an vier Stellen: Bemassung in Schnitt A-A,
   Hinweis 7, Hinweis 8 und Hinweis 11. Ob das inzwischen korrigiert ist,
   ist hier nicht geprueft.
3. Ein **Nebeneffekt** der Aenderung: Ø62,2 ist jetzt dieselbe Bohrung wie
   bei der Glimmerscheibe (Teil 103, Ø62,2 ±0,1) und beim GFK-Ring oben
   (Teil 106, Ø62,2 H11). Eine durchgehende Bohrung laeuft nun durch alle
   drei Teile.
