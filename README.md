# ABEP_Koppeltest

## Struktur

```
CAD/                            Alle CAD-Baugruppen (Inventor .ipt/.iam, Zeichnungen .dwg)
├── Assembly_ABEP_Koppeltest.iam Gesamtbaugruppe
├── RF-Neutralisator/            RF-Neutralisator (aktueller Stand nach Redesign)
│   ├── Innenteil/
│   ├── Archiv_Sicherung_ohne_Federn/  Aeltere Variante ohne Federn, archiviert
│   ├── Zeichnungen/
│   └── OldVersions/              Inventor-Backups, nicht in Git (siehe .gitignore)
├── Aufhängung/                  Aufhängung/Drehscheibe
├── Halterung/                   Halterung (frueher "Koppeltest_Halterung")
├── 19K_001_010_00_A_RIM_10_2019_EFRE_3D_2024_0228/   Aelteres Projekt (historisch, Name gewachsen)
└── 22K_006_020_10_A_ZSB_VAKUUMTANK_F_ALT_TREIB_3D_20230427/  Aelteres Projekt (historisch, Name gewachsen)

Fertigung/                      Zeichnungen (.dwg) und STEP-Dateien (.stp) fuer die Werkstatt,
├── RF-Neutralisator/             gegliedert nach Baugruppe. Manuell gepflegte Kopien aus den
├── Aufhängung/                   jeweiligen CAD/<Baugruppe>/Zeichnungen/-Ordnern - nach jeder
└── Halterung/                    Revision hier manuell nachziehen, sonst veraltet der Stand.

COMSOL/                         Modell- und Geometriedoku zur Simulation (Briefing, Parameter-
                                liste v11) sowie zwei aeltere Feldbilder. Die .mph-Modelle selbst
                                liegen NICHT im Repo.

Ergebnisse/                     Sortierte Sammlung aller Simulationsergebnisse, Stand 2026-11-25.
├── 00_Modelle_und_Geometrie/    Zu jeder Abbildung und jeder Tabelle liegt ein gleichnamiges
├── 01_EM_Kopplung_und_Verluste/ Beiblatt (.md) daneben, das Datenquelle, Modell, erzeugendes
├── 02_Thermik_Betriebspunkt_4MHz/ Skript, Achsen und alle festgehaltenen Parameter nennt.
├── 03_Thermik_Sweep_und_Betriebskarten/  Abbildungen als PNG und PDF, je in einer Variante fuer
├── 04_Druckabhaengigkeit/       die Arbeit und fuer den Vortrag; Tabellen als Text.
├── 05_Analytik_Stossfrequenz_und_Optimum/
└── 99_Veraltet_vor_Geometrie_v11/

Praesentation/                  LaTeX-Vortragsfolien
```

Gesamtueberblick ueber das Projekt: `Ergebnisse/00_Modelle_und_Geometrie/ABEP_Gesamtzusammenfassung.md`
(Stand 28.11.2026, deckt Konstruktion, COMSOL und Aufhaengung ab).

Einstieg in die Ergebnisse ueber `Ergebnisse/README.md` (Index aller 21 Abbildungen
mit Zuordnung zu den alten `abbNN`-Namen) und `Ergebnisse/BEFUNDE_UND_OFFENE_PUNKTE.md`
(Fallstricke in den Daten, offene Punkte) — letzteres vor jeder Weiterverwendung lesen.

## Hinweise

- `OldVersions/`-Ordner werden von Autodesk Inventor automatisch beim Speichern
  angelegt (Tools -> Application Options -> Save-Tab -> "Old versions to keep",
  auf 0 stellen, um es abzuschalten).
  Sie sind seit der Repo-Reorganisation (2026-10) nicht mehr Teil von Git —
  die Git-Historie uebernimmt die Versionierung. Lokal bleiben sie auf der
  Platte, soweit Inventor sie weiterhin anlegt.
- Grosse CAD-Binaerformate (`*.ipt`, `*.iam`, `*.dwg`, `*.stp`) laufen seit
  2026-10 ueber Git LFS. Fuer bereits aeltere committete Dateien gilt das erst,
  sobald sie das naechste Mal gespeichert und committet werden.
- `Ergebnisse/` enthaelt **Kopien**. Die Abbildungen und Datendateien entstehen
  ausserhalb des Repos mit `RFN_plot_results.py` und `nu_m_plots.py` in
  `Documents/Python utilities/`. Nach einem neuen Plotterlauf muessen die Kopien
  hier manuell nachgezogen werden, sonst veraltet der Stand. Dasselbe gilt fuer
  die PDFs in `Praesentation/img/`, die `slides.tex` noch unter den alten
  `abbNN`-Namen einbindet.
