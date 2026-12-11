# ABEP_Koppeltest — Projektkontext

Masterarbeit Konrad Wehkamp, PTRA an JLU Gießen und THM. Betreuung Jana Zorn
(I. Physikalisches Institut, AG Ionentriebwerke). Ziel ist der Koppeltest
eines selbst entwickelten RF-Neutralisators (RFN, RIT4-Größe) mit dem
RIT10-Gitterionentriebwerk im Vakuumtank.

Drei Stränge laufen parallel: COMSOL-Simulation des RFN (EM und Thermik),
Konstruktion bis zum Zeichnungssatz v14, und die Aufhängung für den Tank.

---

## Zuerst lesen

| Datei | Wofür |
|---|---|
| `Ergebnisse/00_Modelle_und_Geometrie/ABEP_Gesamtzusammenfassung.md` | **Gesamtüberblick**, Stand 28.11.2026. Zeitachse, Konstruktion, COMSOL, Aufhängung, offene Punkte. Reicht weiter als alles andere hier. |
| `Ergebnisse/README.md` | Index der 21 sortierten Abbildungen und 15 Tabellen |
| `Ergebnisse/BEFUNDE_UND_OFFENE_PUNKTE.md` | **Fallstricke.** Vor jeder Weiterverwendung von Zahlen lesen. |
| `Ergebnisse/WAS_NEU_RECHNEN.md` | Was mit v13 neu gerechnet werden muss und was übertragbar bleibt |
| `Ergebnisse/BELEGE.md` | **Belegkonvention.** Jede Zahl muss auf eine benannte Quelle zurückführbar oder als unbelegt gekennzeichnet sein. |
| `BERICHT_KAPITELPRUEFUNG.md` | Prüfung der neun Kapitel des Spezialisierungsmodul-Berichts: Zitierdichte, vorhandene TODO-Notizen, Referenzvorschläge |
| `BERICHT_KAPITEL4_PRUEFUNG.md` | Kapitel 4 im Detail: Belegstellen mit Zeilennummern, Normen ohne Eintrag, Strukturproblem |
| `BERICHT_KAPITEL5_PRUEFUNG.md` | Kapitel 5 im Detail: fehlende Abbildungen, Glas-Widerspruch, unbelegte Plasmamessung |

---

## Die wichtigsten Fallstricke in Kurzform

Ausführlich in `Ergebnisse/BEFUNDE_UND_OFFENE_PUNKTE.md`.

1. **Die Sammlung `Ergebnisse/` endet bei `Spule_test_15`, Geometrie v11.**
   Der aktuelle Stand ist v13 dünn (`Spule_test_19`), rund 2 bis 6 K
   kühler. Beim Zitieren den Modellstand dazuschreiben.
2. **Im Nachtsweep nur `Tkorr_*` verwenden, nie `T_max_*`.** Die Rohspalten
   sind ein Artefakt einer falschen Wärmelast.
3. **Die „Ist-Zustand"-Zahlen mit Edelstahl sind unbestätigt.** Das Modell
   war elektrisch durchgängig Aluminium.
4. **Betriebskarten über den Strom aufspannen, nicht über die Leistung.**
   Der heißeste Punkt liegt an der Stromgrenze, nicht bei voller Leistung.
5. **Amplitude und Effektivwert nicht verwechseln**, Faktor √2. Die
   Achsenbeschriftung unterscheidet `I` von `Î`.

---

## Wo was liegt

| Ort | Inhalt |
|---|---|
| `CAD/` | Inventor-Baugruppen, Hauptstand v13 dünn auf `main` |
| `Fertigung/` | Zeichnungen und STEP für die Werkstatt, manuell gepflegte Kopien |
| `COMSOL/` | Geometrie- und Parameterdoku. **Keine `.mph` im Repo.** |
| `Ergebnisse/` | sortierte Abbildungen und Tabellen mit Beiblättern |
| `Praesentation/` | LaTeX-Foliensätze |
| `Y:\Zwischenspeicher\Konrad\COMSOL-ABEP\` | **die Modelle und Auswertungsskripte**, Netzlaufwerk |
| `C:\Users\kw\Documents\Python utilities\RFN_plot_results\` | Plotskript und Datendateien, **außerhalb des Repos** |
| `C:\Users\kw\Documents\Python utilities\LXCat\` | Stoßquerschnitte, Analytik |
| `C:\Users\kw\Documents\Spezialisierungsmodul\` | LaTeX-Bericht, **außerhalb des Repos** |

Der Plotter läuft mit
`C:\Users\kw\Documents\Python utilities\.venv\Scripts\python.exe`
(matplotlib 3.11, numpy 2.5). Das globale Python 3.14 hat kein matplotlib.
Datendateien müssen im selben Ordner wie das Skript liegen.

---

## Was ich nicht sehen kann

Die Projektablage des Claude-Projekts **ABEP** (dort unter `claude/`) hat
über 70 Dokumente. Claude Code hat **keinen Zugriff** darauf — nur auf das
lokale Dateisystem. Was gebraucht wird, muss als Datei vorliegen.

Bereits lokal: die sieben Dokumente in
`Ergebnisse/00_Modelle_und_Geometrie/Projektdokumente/`.

Ebenso unzugänglich sind Chats auf claude.ai. Lokale Claude-Code-Sitzungen
sind lesbar.

---

## Konventionen

**Sprache.** Deutsch, auch in Kommentaren und Dateinamen. Keine Umlaute in
Datendateien und Parameternamen (Kodierungsärger), in `.md` und in
Beschriftungen dagegen schon.

**Benennungen.** Informationshaltig und selbsterklärend. Keine Kürzel wie
„Weg B" — das heißt „neues Design, Aluminium-Unterring". Jede Datei soll
aus ihrem Namen heraus einzuordnen sein.

**Selbsttragende Dateien.** Zu jeder Abbildung und jeder Tabelle in
`Ergebnisse/` gehört ein gleichnamiges Beiblatt mit Datenquelle, Modell,
erzeugendem Skript, Achsen, **allen festgehaltenen Parametern** und den
Einschränkungen. Wer eine Datei öffnet, soll nichts nachschlagen müssen.

**Abbildungen.** Okabe-Ito-Palette, STIX-Schrift, nie zwei y-Achsen,
Legende über dem Diagramm, und jede Abbildung trägt ihre festgehaltenen
Parameter als graue Fußzeile. Zahlen darin werden aus den Daten gelesen,
nicht eingetippt. Für Temperaturfelder eine sequenzielle Rampe, kein
Regenbogen.

**Belege.** Das ist eine wissenschaftliche Arbeit: **jede Zahl und jede
Aussage muss auf eine benannte Quelle zurückführbar oder ausdrücklich als
unbelegt gekennzeichnet sein.** Die fünf Quellenklassen und das Register
stehen in `Ergebnisse/BELEGE.md`. Kein Lehrbuchwissen ohne Quellenangabe,
keine Aussage über Zweck oder Absicht ohne Beleg, und eigene Rechnungen
immer als solche kennzeichnen, mit den Eingangsgrößen.

Widersprechen sich zwei Quellen, gilt die jüngere — und der Widerspruch
gehört in die Befundliste, nicht stillschweigend aufgelöst.

---

## COMSOL-Arbeitsregeln

Aus den Projektdokumenten, sie gehören in den Methodenteil der Arbeit:

- COMSOL 6.2 nur auf dem Campus-Rechner, geteilte Lizenz. **STEP-Import
  geht dort nicht** — Geometrie parametrisch aus Polygonen, Punktlisten in
  Metern.
- Nie das Original bearbeiten, nur eine Session, Session sauber schließen.
- **Ein Fall ist erst ein Fall, wenn alle seine Parameter in derselben
  Sweepzeile stehen.** Daran ist die Ist-Zustand-Reihe gescheitert.
- COMSOL teilt rotierte Flächen in vier Viertel. Auswahlen als Zylinder-
  oder Box-Auswahl bauen, nie anklicken.
- Elementzahl pro Gebiet messen, nicht schätzen. Ein einziger Größenknoten
  erzeugte 21 von 22,7 Millionen Elementen.
- Jeden Test mit einem einklammernden Paar planen. Ein gescheiterter Lauf
  ist in diesem Modell normal.
- `LinErr` ist die aussagekräftige Größe, `LinRes` wird bei 4 MHz vom
  Skalenbruch der A-Formulierung verseucht.
- Produktionseinstellung: `R_air` 300 mm, `h_vak_max` 40 mm,
  `sigma_vak` 0,5 S/m.

---

## Fester Betriebspunkt

Sofern nicht anders angegeben: `f` = 4 MHz, `I₀` = 5 A Scheitelwert,
`P_wand` = 60 W auf die Glasinnenwand, `T_amb` = 293,15 K. Plasmabasis bei
0,02 mbar: `n_e` = 3,5e17 m⁻³, `T_e` = 4,5 eV, `T_g` = 430 K.

Die Leistungskette:

    P_ohm   = (1 − eta_k) · P_in
    P_wand  = eta_k · f_wand · P_in
    I_Spule = I_ref · sqrt(P_ohm / P_met_ref)      I_ref = 5 A Amplitude

---

## Git

Große CAD-Binärformate (`*.ipt`, `*.iam`, `*.dwg`, `*.stp`) laufen seit
2026-10 über Git LFS. `OldVersions/`-Ordner sind nicht in Git.
Hauptstand auf `main`, Varianten in eigenen Branches (z. B. `staebe-4mm`).
