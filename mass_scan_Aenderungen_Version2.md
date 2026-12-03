# Massenscan-GUI – Änderungen von Version 1 zu Version 2

| | |
|---|---|
| **Version 1** | `mass_scan.txt` (unverändert, als Referenz) |
| **Version 2** | `mass_scan.py` |
| **Stand** | 01.12.2026, Commit `1887d0d` |
| **Getestet** | nur im Simulationsmodus, **nicht an der Anlage** |

Die GUI steuert einen Massenscan mit dem großen Ablenkmagneten: Die
Magnet-Steuerspannung wird über die NI-DAQ-Karte (BNC-2090A, AO) schrittweise
erhöht. An jedem Punkt werden das Gaussmeter (AI) und der Ionenstrom
(Picoamperemeter über GPIB) gemessen.

---

## 1  Start

Mit Hardware (auf dem Messrechner müssen `nidaqmx` und `pyvisa` installiert sein):

    python mass_scan.py

Ohne Hardware, im Simulationsmodus:

    python mass_scan.py --sim

Der Simulationsmodus schaltet sich auch von selbst ein, wenn `nidaqmx` oder
`pyvisa` fehlen. Oben links erscheint dann „⚠ SIMULATION“.

Auf diesem Rechner läuft das Skript mit
`C:\Users\kw\Documents\Python utilities\.venv\Scripts\python.exe`.
Das globale Python 3.14 hat kein matplotlib.

---

## 2  Vor dem ersten Einsatz an der Anlage

Diese Konstanten stehen oben in `mass_scan.py` und müssen zur Anlage passen:

| Konstante | Standard | Bedeutung |
|---|---|---|
| `V_MIN` | 0,0 V | kleinste erlaubte Steuerspannung |
| `V_MAX` | 10,0 V | größte erlaubte Steuerspannung, **an das Netzgerät anpassen** |
| `RAMP_RATE_V_S` | 0,5 V/s | Rampgeschwindigkeit bei großen Sprüngen |
| `RAMP_STEP_V` | 0,01 V | Schrittweite der Rampe |
| `MAX_JUMP_V` | 0,05 V | kleinere Sprünge werden direkt gesetzt |
| `MIN_STEP_V` | 0,5 mV | kleinste erlaubte Schrittweite (≈ DAQ-Auflösung) |
| `GAUSS_RATE_HZ` / `GAUSS_PERIODS` | 1000 Hz / 5 | Gaussmeter-Abtastung: 100 Samples über 5 Netzperioden |
| `QUIT_TIMEOUT_S` | 60 s | so lange wartet „Beenden“ auf das Herunterfahren |

Empfohlen ist ein kurzer erster Scan mit wenigen Punkten. Mit echter Hardware
ungeprüft sind diese drei Teile:

1. **Gaussmeter-Messung** mit Sample-Clock (`cfg_samp_clk_timing`, endliche
   Erfassung). Die alte Version hat Einzelwerte gelesen.
2. **AO-Task**, der jetzt den ganzen Scan über offen bleibt (statt eines neuen
   Tasks pro Schritt).
3. **Zero-Korrektur** des Picoamperemeters. Sie verwendet die Befehlsfolge aus
   dem Handbuch des Keithley 6485/6487 und ist standardmäßig **aus**.

---

## 3  Neu: Scan mit Segmenten

Bisher gab es nur eine feste Schrittweite über den ganzen Bereich. Jetzt lässt
sich der Bereich in Abschnitte teilen. Um erwartete Peaks wird fein gemessen,
in Bereichen ohne Signal grob und mit weniger Strommessungen.

### Bedienung

- **Sidebar → Scan-Modus:** „Segmente“ (Standard) oder „Gleichmäßig“.
  „Gleichmäßig“ arbeitet wie bisher mit Start, Inkrement und Schrittzahl.
- **Tab „Scan-Plan“, links:** Tabelle der Segmente, jeweils mit Start, Ende,
  Schritt und Messungen pro Punkt.
  - Ein Klick auf eine Zeile lädt das Segment in die Eingabefelder.
  - Mit „Hinzufügen“, „Ändern“, „Entfernen“ und „Alle löschen“ wird die
    Tabelle bearbeitet.
  - Mit „Speichern …“ und „Laden …“ wird der Plan als JSON-Datei gesichert.
- **Tab „Scan-Plan“, rechts → „Automatisch aus Peakliste“:**
  - Erzeugt den Plan aus der Peaktabelle `PEAK_DB`.
  - Eingaben sind Energie, Bereich, Fein- und Grobschritt, der Rand um jeden
    Peak sowie die Messungen pro Punkt für fein und grob.
  - Peaks, deren Bereiche sich überlappen (z. B. N₂⁺, NO⁺, O₂⁺), werden zu
    einem gemeinsamen feinen Abschnitt zusammengefasst.
- **Zusammenfassung unter der Tabelle:** Punktzahl, geschätzte Dauer und der
  Vergleich mit einem gleichmäßigen Scan in Feinschrittweite (Zeitersparnis
  in %).
- **Vorschau:** Darunter ist die Schrittweite über der Steuerspannung
  aufgetragen, mit den Peakbändern. Auch im Tab „Massenspektrum“ zeigen kleine
  Striche an der x-Achse, wo gemessen wird.

### Regeln

- Gemessen wird **immer aufsteigend**, auch wenn sich Segmente überlappen. So
  liegt der Magnet stets auf demselben Ast der Hysteresekurve.
- Punkte aus überlappenden Segmenten werden zusammengefasst; dabei gilt die
  größere Messanzahl.
- Das Ende jedes Segments wird immer mitgemessen.

### Beispiel mit den Standardwerten

Bereich 0,40–1,20 V bei 1400 eV, fein 2 mV mit 10 Messungen, grob 20 mV mit
3 Messungen, Rand 10 mV, 10 NPLC, Einschwingzeit 0,2 s:

| | Punkte | geschätzte Dauer |
|---|---|---|
| gleichmäßig 2 mV, 10 Messungen | 401 | ≈ 17 min |
| Segmente (11 Abschnitte) | 207 | ≈ 8,5 min |

Das ist rund **50 % weniger Messzeit**. Die Dauern sind mit der Zeitschätzung
des Programms gerechnet, nicht an der Anlage gemessen.

---

## 4  Behobene Fehler

| # | Fehler in Version 1 | Auswirkung | Lösung in Version 2 |
|---|---|---|---|
| 1 | „Programm beenden“ rief sofort `os._exit(0)` auf (V1, Z. 1233–1240) | Bei laufendem Scan blieb der **Magnet auf der letzten Spannung**, Zero-Check blieb aus | Beenden fragt nach, bricht den Scan ab und wartet, bis der Magnet über die Rampe auf 0 V ist. Hängt der Thread länger als 60 s, wird der AO notfalls direkt auf 0 gesetzt; gelingt das nicht, erscheint eine Warnung. |
| 2 | Gespeichert wurde nur bei Erfolg (V1, Z. 1157, 1173) | Bei einem Hardware-Fehler gingen **alle Messdaten verloren** | Die CSV wird Punkt für Punkt geschrieben. Am Ende steht der Status: fertig, abgebrochen oder Fehler mit Meldung. |
| 3 | `"1 " in speed_str` traf auch „0.01 NPLC“ (V1, Z. 912–914, 848–850) | „Fast“ lief in Wahrheit mit **1 NPLC**, die Dauerschätzung war falsch | Feste Zuordnung `SPEED_OPTIONS` von Anzeige zu NPLC |
| 4 | Abbruch schickte `"done"` | Abbruch wurde als „✓ Fertig, 100 %“ angezeigt | Eigener Status „abgebrochen“ mit Punktzahl; ein angefangener Punkt wird verworfen |
| 5 | `_last_save_path` war `None`, `getattr` lieferte `None.parent` (V1, Z. 1205) | Absturz beim Klick auf den Dateinamen vor dem ersten Scan | Abfrage auf `None`; bei vorhandener Datei markiert der Explorer sie direkt |
| 6 | `var_daq.get()` / `var_gpib.get()` im Worker-Thread (V1, Z. 755, 788) | Tkinter ist nicht threadsicher; seltene, schwer reproduzierbare Fehler | Werte werden vor dem Thread-Start gelesen; die GPIB-Verbindung wird über die Queue an die GUI übergeben |
| 7 | `KeyRelease` schrieb die Werte per `DoubleVar.set()` zurück (V1, Z. 833–835) | Eingabefelder formatierten sich beim Tippen um („1“ → „1.0“) | Felder werden nur gelesen, nie zurückgeschrieben |
| 8 | Bedienelemente während des Scans aktiv | „Connect“ konnte die vom Scan genutzte GPIB-Verbindung schließen, „Zurücksetzen“ leerte die Daten mitten im Scan | Während des Scans ist alles außer „Abbrechen“, „Beenden“ und den Anzeigeoptionen gesperrt |
| 9 | Eine im Scan selbst geöffnete GPIB-Verbindung wurde nie geschlossen | Ressourcen-Leck | Die eigene Verbindung wird am Scanende geschlossen; die von „Connect“ bleibt offen |

---

## 5  Weitere Verbesserungen

### Sicherheit

- **Spannungsgrenzen** `V_MIN`/`V_MAX` werden dreifach geprüft:
  - bei der Eingabe
  - vor dem Setzen jeder Spannung
  - durch den Treiber, weil der AO-Kanal mit diesen Grenzen angelegt wird
- **Rampe** statt Sprung bei Änderungen über 50 mV: von 0 V auf die
  Startspannung, am Ende zurück auf 0 V, und bei großen Grobschritten.
- **Abbrechen wirkt sofort**, auch während Einschwingzeit oder Rampe.
  Abgebrochen wird über ein `threading.Event` statt über `time.sleep`.

### Messung

- **Gaussmeter:** ein hardware-getakteter Task mit 100 Samples bei 1 kHz, also
  genau 5 Netzperioden. Dadurch mittelt sich 50 Hz heraus. Vorher waren es
  5 Einzelwerte in zufälligen Abständen.
- **B vor und nach der Strommessung:** `B_mean` ist der Mittelwert aus beiden
  Messungen, `B_drift_V` die Differenz. Ist die Drift groß, ist die
  Einschwingzeit zu kurz.
- **Einschwingzeit für den ersten Punkt** ist getrennt einstellbar
  (Standard 2 s).
- **Vorkonditionierung** (optional): Vor dem Scan fährt der Magnet
  0 → U → 0 V. Das legt den Hysterese-Zustand fest und macht Scans
  reproduzierbar.
- **Zero-Korrektur** des Picoamperemeters vor dem Scan (optional).
- **Überlauf** des Keithley (±9,9E37) wird als NaN erkannt, nicht mitgemittelt
  und in der Tabelle orange markiert.
- **I_sem** (Standardfehler des Mittelwerts) wird zusätzlich zu I_std
  gespeichert.

### Anzeige

- **Restzeit** während des Scans, geschätzt aus dem bisherigen Messtempo.
- **m/q-Achse** (optional) oben im Spektrum. Sie folgt aus U = k·√(m/q·E),
  k ist an die Peaktabelle gefittet (k ≈ 0,00482 bei 1400 eV). Das ist nur
  eine Orientierung, denn Hysterese und Sättigung sind nicht berücksichtigt.
- **Peakmarker für beliebige Energien:** Nicht tabellierte Energien werden aus
  der nächsten Tabellenenergie mit √E skaliert. Ein Hinweis im Plot zeigt das
  an.
- **Peaktabelle** enthält jetzt m/q, das Format ist
  `(Label, m/q, U_min, U_max, Farbe)`.
- **Plot** wird nur noch aktualisiert statt neu aufgebaut und höchstens
  4-mal pro Sekunde gezeichnet. Ein unsichtbarer Tab wird nicht gezeichnet.
  Dadurch bleibt die GUI auch bei tausenden Punkten flüssig.
- **Tooltips** zeigen die Antwort auf `*IDN?`, Fehlermeldungen der Verbindung
  und den vollen Dateipfad.

---

## 6  CSV-Format

Dateiname: `mass-scan_JJJJ-MM-TT_hh-mm-ss.csv` im eingestellten
Speicherordner.

**Aufbau der Datei:**

- Kopfzeilen mit `#`: Datum, Geräte und Kanäle, GPIB-IDN, Modus, NPLC,
  Einschwingzeiten, Vorkonditionierung, Zero-Korrektur, Grenzen, Rampe,
  Gaussmeter-Einstellung, Energie und **alle Segmente**.
- Eine Zeile mit den Spaltennamen.
- Die Datenzeilen.
- Am Ende `# Status: …` und `# Ende: … Dauer … Punkte n/N`.

Die Kopfzeilen enthalten keine Umlaute.

| Spalte | Einheit | Inhalt |
|---|---|---|
| `Schritt` | – | laufende Nummer |
| `U_control_V` | V | Magnet-Steuerspannung |
| `B_mean_V` | V | Gaussmeter, Mittel aus vorher und nachher |
| `B_std_V` | V | Streuung der Einzelsamples |
| `B_drift_V` | V | B(nachher) − B(vorher) |
| `I_mean_A` | A | mittlerer Ionenstrom |
| `I_std_A` | A | Standardabweichung der Einzelmessungen |
| `I_sem_A` | A | I_std / √n |
| `n_meas` | – | Messungen an diesem Punkt |
| `n_overflow` | – | davon Überläufe (nicht gemittelt) |
| `t_s` | s | Zeit seit Scanstart |

Einlesen, z. B. mit pandas:

    pd.read_csv(pfad, comment="#")

Kann die Datei während des Scans nicht geschrieben werden, z. B. weil ein
Netzlaufwerk weg ist, gibt es eine Warnung. Am Ende wird dann eine
Rettungskopie `…_RETTUNG.csv` im Benutzerordner angelegt.

**Achtung, inkompatibel zu Version 1:** Die Spalten sind andere. Version 1
hatte nur `U_control_V, B_mean_V, B_std_V, I_mean_A, I_std_A`. Auswerteskripte
müssen die Spalten über ihren Namen ansprechen, nicht über die Position.

---

## 7  Test im Simulationsmodus

Getestet am 01.12.2026 mit Python 3.14, matplotlib 3.11 und numpy 2.5,
automatisch und mit Bildschirmfotos der GUI:

| Test | Ergebnis |
|---|---|
| Planlogik: aufsteigend, keine doppelten Punkte, jeder Peak-Mittelpunkt fein gerastert | bestanden |
| Grenzprüfung: Ende < Start, Schritt < 0,5 mV, Spannung < 0 V oder > 10 V werden abgelehnt | bestanden |
| Segment-Scan (9 Punkte) bis zum Ende, CSV vollständig und ASCII | bestanden |
| Abbruch nach 5 Punkten: Status „abgebrochen“, 5 Punkte in der CSV | bestanden |
| Simulierter Gaussmeter-Ausfall: Status „Fehler“, bisherige Punkte gespeichert, Magnet auf 0 V | bestanden |
| Beenden während des Scans: wartet auf 0 V, CSV mit Status „abgebrochen“ | bestanden |
| Plan als JSON speichern und laden | bestanden |
| Voller Standardplan (207 Punkte, Fast): geschätzt 1 min 17 s, gemessen 1 min 05 s | plausibel |

**Nicht getestet** sind echte NI-DAQ-Hardware, das Keithley über GPIB und das
Verhalten des Magneten selbst: Einschwingzeit, Hysterese, Sättigung.

---

## 8  Offene Punkte

- `V_MAX` und `RAMP_RATE_V_S` an das Magnetnetzgerät anpassen (Abschnitt 2).
- Prüfen, ob 0,2 s Einschwingzeit reichen. Dafür die Spalte `B_drift_V` des
  ersten echten Scans ansehen.
- Die Peaktabelle beruht auf Bändern der Steuerspannung bei 1400 eV. Für
  andere Energien ist die √E-Skalierung nur eine Näherung. Besser wäre eine
  Kalibrierung über das gemessene B-Feld.
- Die linke Leiste ist hoch. Auf kleinen Bildschirmen kann das Feld für den
  Speicherordner unten abgeschnitten sein.
