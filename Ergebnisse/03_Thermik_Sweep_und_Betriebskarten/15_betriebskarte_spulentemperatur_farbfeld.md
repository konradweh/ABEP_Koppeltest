# 15 — Betriebskarte der Spulentemperatur als Farbfeld ueber Frequenz und Strom

**Bilddateien.** `Abbildungen_Arbeit/15_betriebskarte_spulentemperatur_farbfeld.png` und `.pdf` (schmal, kleine Schrift, fuer den Fliesstext der Arbeit) sowie `Abbildungen_Vortrag/15_betriebskarte_spulentemperatur_farbfeld.png` und `.pdf` (breiter, grosse Schrift, fuer 16:9-Folien). Inhaltlich identisch, nur anders gesetzt.

| Groesse | Wert |
|---|---|
| Thema-Ordner | `03_Thermik_Sweep_und_Betriebskarten` |
| Datengrundlage | `Tabellen/nachtsweep_druckvariation_rohdaten.csv`, ausschliesslich die Spalte `Tkorr_max_Spule_K` |
| Modell / Rechnung | COMSOL-Nachtsweep vom 18./19.11.2026, 136 Punkte ueber Druck, Frequenz und Strom. Geometrie v11, Aluminium-Unterring. Die Thermik ist **nachtraeglich per Regression korrigiert**, siehe unten. |
| Erzeugt mit | `RFN_plot_results.py` (liegt in `Documents/Python utilities/RFN_plot_results/`, ausserhalb des Repos), Funktion `abb16_betriebskarte_farbfeld()` |
| Frueherer Dateiname | `abb16_betriebskarte_farbfeld` |
| Stand der Daten | 19.11.2026 |

## Was zu sehen ist

Die Spulentemperatur als Farbflaeche ueber Frequenz und Spulenstrom.
Anders als Abbildung 13, die dieselbe Frage mit Kurvenscharen beantwortet,
zeigt das Farbfeld auch die Flaeche zwischen den Rechenpunkten und macht
sichtbar, wo es im Betriebsbereich ueberhaupt kuehl bleibt. Die
Rechenpunkte bleiben als graue Punkte sichtbar, damit erkennbar ist, wie weit
man der Flaeche an einer Stelle trauen kann. Die gestrichelte waagerechte
Linie ist die Strombegrenzung des Sweeps.

## Achsen und Kurven

- x: Frequenz `f` in MHz, logarithmisch
- y: Spulenstrom, **Amplitude** `I_Spule` in A
- Farbe: Maximaltemperatur der Spule in Grad Celsius, Rampe hell nach dunkel
  (Sand ueber Orange und Rot nach Dunkelbraun), Stufen zu 10 K
- weisse Hoehenlinien mit Beschriftung alle 50 K
- graue Punkte: die tatsaechlich gerechneten Punkte
- gestrichelte graue Linie: Strombegrenzung

## Festgehaltene Groessen

| Groesse | Wert |
|---|---|
| Gas | Luft, Druck `p` = 0,01 bis 0,1 mbar — der Druck **laeuft mit**, anders als bei allen Bildern davor |
| Leistungsbereich | steht als `P_ges` = ... W in der Bildfusszeile, aus den Daten gerechnet |
| Wandanteil | `f_wand` = 0,22 |
| Umgebungstemperatur | `T_Umg` = 293,15 K, angenommen |
| Waermeuebergang Unterring | `h_anb` = 2000 W/(m^2 K) |
| Waermeleitfaehigkeit GFK/Stahl | `k_tr` = `k_st` = 160 W/(m K) |
| Abstrahlung ins Vakuum | `sigma_vak` = 0,5 |
| Konfiguration | neues Design, Aluminium-Unterring |
| Geometrie | v11 |

## Wie es entstanden ist

Die Punkte werden in **normierten** Koordinaten vernetzt, nicht in den
rohen: ueber dem rohen `f` waeren die Dreiecke extrem gestreckt, weil `f` eine
Dekade logarithmisch ueberstreicht und `I` nicht. Gezeichnet wird danach mit
den echten Werten. Die Vernetzung deckt nur die konvexe Huelle der Punkte ab,
die Flaeche hoert also dort auf, wo gerechnet wurde.

## Einschraenkungen

**Nur `Tkorr_max_*` ist gueltig, nie `T_max_*`.** Der Nachtlauf hat die
Waermelast mit einem festen `eta_k` = 0,88 angesetzt statt mit der echten
Plasmaleistung aus dem EM-Ergebnis. Die Rohspalten `T_max_*` sind dadurch
nahezu druckunabhaengig geworden — bei 14 A steht fuer 0,02 / 0,04 / 0,07 /
0,1 mbar viermal exakt 523,3 K Glasmaximum, obwohl die echte Plasmaleistung
28 bis 114 W ueberstreicht. Wer sie plottet, zeichnet ein Artefakt. Die
`Tkorr_*`-Spalten sind nachtraeglich per Regression ueber alle 136 Punkte auf
die echte Last umgerechnet (Eingang: Plasmalast, Cu- und Randverluste, `f`);
Kreuzvalidierungsfehler 1,2 K am Glas, 3,4 K an der Spule, hoechstens 0,2 K
fuer Dichtring, Blende und Klemmring.

**Die Karte ist ueber den Druck gemittelt und damit mehrdeutig.** Die
Spulentemperatur haengt echt von `f`, `I` *und* `p` ab. Bei gleicher Frequenz
und nahezu gleichem Strom (unter 4 Prozent Unterschied), aber verschiedenem
Druck, bleiben im Median 4 K und maximal 38 K Differenz. Das Skript rechnet
diese Streuung mit und schreibt sie in die Fusszeile; die Farbe darf deshalb
nicht auf das Kelvin genau gelesen werden.

**Der heisseste Punkt liegt nicht bei voller Leistung**, sondern an der
Stromgrenze bei schlechter Kopplung: 0,1 mbar, 8 MHz, 14 A bringen nur
128,7 W ins Plasma, die Spule erreicht aber 641,5 K — mehr als jeder
150-W-Punkt (hoechstens 615,3 K). Deshalb ist die Karte ueber `I` aufgespannt
und nicht ueber `P_in`.

**Altlast in der Fusszeile.** Das Plotskript setzt in diese eine Abbildung
den Baustein `K_WEGB = "Weg B"` neben `K_NEU`. "Weg B" ist dieselbe Sache wie
"neues Design, Aluminium-Unterring", der Begriff stammt aus einer frueheren
Benennung. Die Fusszeile nennt die Konfiguration damit doppelt, einmal klar
und einmal kryptisch. Siehe `../BEFUNDE_UND_OFFENE_PUNKTE.md`.

## Belege

Nach der Konvention in [`../BELEGE.md`](../BELEGE.md).

| Angabe | Beleg |
|---|---|
| Zahlenwerte | `Tabellen/nachtsweep_druckvariation_rohdaten.csv`, Spalte `Tkorr_max_Spule_K` |
| Achsen, Farben, Kurvenauswahl | `RFN_plot_results.py`, Funktion `abb16_betriebskarte_farbfeld()` |
| Einordnung und Randbedingungen | `../00_Modelle_und_Geometrie/nachtsweep_simulationsdaten_uebersicht_original.md` und `nachtsweep_konstanten_und_formeln.json` (Konstanten, Korrekturverfahren, Kreuzvalidierung) |
| Eigene Rechnung | Gegenprobe der `sigma_p`-Formel gegen die CSV: 144,87 S/m bei 0,02 mbar und 4 MHz, exakt |
