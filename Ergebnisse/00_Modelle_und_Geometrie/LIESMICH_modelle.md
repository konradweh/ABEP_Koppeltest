# Modelle, Geometrie und Parameter

Dieser Ordner beantwortet die Frage, *womit* gerechnet wurde. Jede Abbildung
und jede Tabelle in den Ordnern 01 bis 05 verweist auf eines der Modelle
unten.

---

## Wichtig vorweg: die COMSOL-Modelle selbst liegen nicht hier

Auf diesem Rechner (`C:\Users\kw`) existiert **keine einzige `.mph`-Datei**.
Die eigentlichen COMSOL-Modelle liegen woanders — anderer Rechner,
Netzlaufwerk oder Institutsserver. Was hier liegt, ist die Dokumentation der
Geometrie und der Parameter, nicht das Modell.

Wer die Ergebnisse nachrechnen will, braucht zusaetzlich:

- `Spule_test_15_thermik.mph` (das Arbeitsmodell ab November 2026)
- `Spule_test_10.mph` (das Ausgangsmodell, Stand vor Geometrie v11)

---

## Modell A — `Spule_test_10.mph`, Ausgangsmodell

| | |
|---|---|
| Rolle | Ausgangspunkt, aus dem Geometrie v11 entwickelt wurde |
| Gebiete | elf |
| Geometriestand | vor v11 |
| Verwendet fuer | die Feldbilder im Ordner `99_Veraltet_vor_Geometrie_v11` |
| Belegt in | `geometrie_v11_beschreibung.md`, Abschnitt oben |

Untere Aufnahme noch in der alten Bauform: Ring_unten aus Aluminium,
Isolierring, axialer Dichtring und Wellenfeder. Diese vier Teile gibt es in
v11 nicht mehr. Glas, Spule, Vakuumkugel und Abdeckblech sind unveraendert
uebernommen worden.

**Ergebnisse aus diesem Modell sind nicht mit v11 vergleichbar.** Die
Kontaktflaechen haben sich grundlegend geaendert, und damit das ganze
Thermikverhalten.

---

## Modell B — `Spule_test_15_thermik.mph`, Arbeitsmodell

| | |
|---|---|
| Rolle | liefert praktisch alle Ergebnisse in den Ordnern 01 bis 04 |
| Gebiete | zwoelf |
| Geometriestand | v11 (neue Blendenaufnahme), Stand 23.10.2026 |
| Parameterdatei | `geometrie_v11_parameterliste.txt` |
| Geometriebeschreibung | `geometrie_v11_beschreibung.md` |
| Quelle der Masse | `RFN_Aufnahme_Parameter.xlsx`, Stand v5d |
| Relevante Studie | Studie 3 (Thermik), Lauf vom 06.11.2026 abends |
| Belegt in | den Kopfzeilen von `rfn_08` und `rfn_09`, siehe Ordner 01 und 03 |

### Was sich gegenueber Modell A geaendert hat

Die untere Aufnahme ist neu konstruiert, nicht nur umparametriert:

- Isolierring wird zum **GFK-Traeger**, Ring_unten zum **Edelstahlring**,
  beide als neue Profile in derselben Rolle
- **Klemmring** und ein **flacher O-Ring** kommen dazu
- `Vakuum_nut` faellt weg, die Restspalte der neuen Nut haengen an
  bestehenden Vakuumgebieten
- Bei Blende und oberem GFK-Ring reichten geaenderte Zahlenwerte

Die Kontaktflaechen sind der eigentliche Unterschied. Die Blende lag vorher
an knapp 80 mm^2 am Glas und an gut 150 mm^2 an GFK. Jetzt liegt sie mit
2410 mm^2 auf dem Stahl-Klemmring und mit gut 1000 mm^2 am GFK-Traeger. Der
obere GFK-Ring hat **keinen** Metallkontakt mehr, er schwebt 0,3 mm ueber dem
Stahl. Die neue Waermesenke ist die Auflage des Edelstahlrings auf der
Frontplatte.

### Koordinaten

COMSOL zaehlt `z` anders als die Konstruktion:

    z_COMSOL = z_Konstruktion − 27,35 mm

Der Glasboden liegt bei `z_COMSOL` = −26,85 mm, darauf direkt die Blende.
Alle Masse in `geometrie_v11_parameterliste.txt` sind bereits umgerechnet.
Radien ab der Achse, in Millimetern.

---

## Modell C — Geometrie V12, geplant, aber nicht gerechnet

| | |
|---|---|
| Rolle | der **aktuelle Hardwarestand**. Uebergabe an den COMSOL-Chat vom 03.11.2026 |
| Beschreibung | `Projektdokumente/rfn-comsol-v12-unterring.md` |
| Parameterdatei | `rfn_parameter_v12.txt` — **liegt hier nicht vor** |
| Ergebnisse | **keine.** Kein einziger Datensatz dieser Sammlung ist V12 |

### Was V12 aendert, in einem Satz

Der GFK-Traeger und der Edelstahlring werden **ein einziges Aluminiumteil**,
die Blende wird durch eine 0,15 mm duenne **Glimmerscheibe** vom Aluminium
isoliert, und die Schulter liegt mit sechs statt drei Schrauben auf der
Frontplatte.

### Der Beweis, dass keine Rechnung V12 ist

V12 fasst Traeger und Edelstahlring per Vereinigung zu einem Gebiet
`Unterring` zusammen — „*Innere Raender behalten* ausschalten, damit die
Flaeche bei z −22,85 zwischen beiden verschwindet". Damit hoeren beide auf,
getrennte Gebiete zu sein.

In **allen** vorliegenden Ergebnistabellen stehen sie aber weiterhin als
zwei getrennte Temperaturspalten:

| Datensatz | Stand | Spalten |
|---|---|---|
| 41-Punkt-Sweep | 10.11.2026 | `T_max_Traeger_C` **und** `T_max_Edelstahlring_C` |
| Nachtsweep | 19.11.2026 | `Tkorr_max_Traeger_K` **und** `Tkorr_max_Edelstahlring_K` |

Zusaetzlich fehlt in `geometrie_v11_parameterliste.txt` jeder V12-Parameter:
`t_mi`, `k_mi`, `r_mi_i`, `h_mi`, `k_ur`, `sigma_ur`, `eps_ur`. Und
`r_tr_tasche` steht dort auf 36,5 mm, waehrend V12 36,3 mm verlangt.

> **Damit ist die Frage entschieden**, die diese Sammlung lange offen
> hatte: Die Glimmerscheibe ist in keiner gerechneten Loesung enthalten.
> Sie existiert als Spezifikation, nicht als Ergebnis.

### Die Glimmerscheibe im Detail

0,15 mm dick, zwischen Molybdaenblende und Aluminium-Unterring, auf dem
Taschenboden bei `z_tr_decke` = −26,85 mm, Flaeche r 31,4 bis 36 mm. Der
Ring von r 31,3 bis 31,4 traegt keinen Glimmer und bleibt Spalt.

| Parameter | Wert |
|---|---|
| `t_mi` | 0,15 mm |
| `k_mi` | 0,5 W/(m·K) — Phlogopit/Muskovit liegt bei 0,3 bis 0,6 |
| `r_mi_i` | 31,4 mm |
| `h_mi` | 500 W/(m²K), Sweep 300 bis 2000 |
| `r_tr_tasche` | 36,3 mm (V11: 36,5) |

**Umsetzung als Duenne Schicht.** Knoten *Duenne Schicht*, Schichttyp
*Thermisch resistiv*, mit `t_mi` und `k_mi`, auf der Kontaktkante Blende
oben gegen Taschenboden. Die Flaeche ist per **Zylinder-Auswahl**
(r 31,4 bis 36 bei z −26,85) zu waehlen, nicht per Klick — sie besteht aus
vier Vierteln, und genau daran ist in V11 schon einmal die Auswahl von
`h_anb` gescheitert.

**Der Kontakt ist wichtiger als der Glimmer selbst.** Die beiden trockenen
Grenzflaechen muessen zusaetzlich als Kontaktwiderstand hinein, entweder
als zweiter Knoten *Thermischer Kontakt* mit `h_mi`, oder ueber eine
effektive Dicke

    t_eff = t_mi + k_mi · (2 / h_mi)

Bei `h_mi` = 500 sind das 0,15 + 2,0 = **2,15 mm** — der Kontaktwiderstand
ist also rund vierzehnmal so gross wie der Glimmer.

**Alternative als eigenes Gebiet.** Abschnitt 10 des Dokuments beschreibt
den Glimmer auch als echte Geometrie: `polygon_glimmer_geo_v12.txt`
(4 Punkte, 146 mm³) und `polygon_unterring_mit_glimmer_v12.txt` (12 Punkte,
24 660 mm³). Der Taschenboden liegt dann bei −26,70 statt −26,85. Material:
k 0,5, ρ 2800, cp 880, εr 6, σ 0. **Thermisch sind beide Wege
gleichwertig**, weil der Glimmer nur senkrecht leitet. Das Netz braucht
aber mindestens zwei Elemente ueber die 0,15 mm, sonst zurueck zur Duennen
Schicht.

### Der neue Unterring

Material **Al 6082**, nicht das Reinaluminium aus der Bibliothek:
`k_ur` = 170 W/(m·K), ρ = 2700 kg/m³, cp = 900 J/(kg·K),
`sigma_ur` = 2,5e7 S/m, `eps_ur` = 0,07 (blank gedreht).

Volumenintegral zur Kontrolle: 24 820 mm³ im Modell gegen 23 645 mm³ am
realen Teil, der Unterschied sind Bohrungen und Freistich.

Erwartung laut Uebergabe: Der Verlust im Ring faellt gegenueber Stahl etwa
mit √(σ_St/σ_Al), also auf **rund ein Viertel**. `L` sinkt etwas, weil
Aluminium mehr Fluss verdraengt.

### Was V12 rechnen soll, sobald es laeuft

1. Basislauf `P_wand` 60 W, `h_anb` 2000, `h_mi` 500
2. Sweep `h_mi` 300 / 500 / 1000 / 2000 — was bringt Indium- oder
   Weichkupferfolie unter der Blende?
3. Sweep `h_anb` 500 / 1000 / 2000 / 3000 — was bringen die sechs Schrauben?
4. Leistung 60 / 120 / 150 W: ab wann erreicht der GFK-Ring oben 140 °C, ab
   wann die PEEK-Klemmschrauben 200 °C?

Neue Messpunkte: Blende am Rand r 33,5 / z −27,1 (PEEK-Schrauben),
Unterring-Schulter r 38 / z −17,35 (Vergleich mit Thermoelement),
Temperatursprung ueber die Glimmerschicht.

---

## Die zwei Werkstoffvarianten

Innerhalb von Geometrie v11 wird **ein** Werkstoff variiert, der des
Unterrings. Das ist der Unterschied, den alle Vergleichsabbildungen zeigen:

| Bezeichnung in dieser Sammlung | Unterring | Rolle |
|---|---|---|
| **Ist-Zustand, Edelstahl-Unterring** | 1.4301 | der gebaute Zustand |
| **neues Design, Aluminium-Unterring** | Aluminium | der Vorschlag |

Kennwerte Edelstahl 1.4301 aus der Parameterdatei: `sigma_st` = 1,39e6 S/m
(Skintiefe bei 4 MHz: 213 um), Emissionsgrad `eps_st` = 0,3 (Annahme,
gesweept 0,2 bis 0,5).

> **Begriffshinweis.** In aelteren Dateien und in der Fusszeile von
> Abbildung 15 heisst das neue Design **"Weg B"**. Das ist derselbe Zustand,
> nur die alte Benennung. Sie sagt nichts aus und sollte nicht weiter
> verwendet werden. Siehe `../BEFUNDE_UND_OFFENE_PUNKTE.md`.

---

## Das Thermikmodell und seine Annahmen

Diese fuenf Groessen entscheiden ueber das Temperaturniveau und stehen
deshalb unter jedem Temperaturbild:

| Groesse | Wert | Bedeutung |
|---|---|---|
| `h_anb` | 2000 W/(m^2 K) | Waermeuebergang Unterring an Frontplatte |
| `h_kont` | 500 W/(m^2 K) | Kontaktleitwert in den Bauteilfugen |
| `k_tr` | 160 W/(m K) | Waermeleitfaehigkeit GFK-Traeger |
| `k_st` | 160 W/(m K) | Waermeleitfaehigkeit Edelstahlring |
| `f_wand` | 0,22 | Anteil der Plasmaleistung, der die Glaswand heizt |

Im Nachtsweep (Abbildung 15) tritt an die Stelle von `h_kont` die Abstrahlung
ins Vakuum mit `sigma_vak` = 0,5, und die Umgebungstemperatur ist mit
`T_Umg` = 293,15 K angesetzt.

**Diese fuenf Werte sind der groesste Unsicherheitsposten der ganzen
Rechnung.** Sie verschieben das absolute Temperaturniveau deutlich; die Form
der Kurven ueber der Frequenz haengt erheblich weniger an ihnen. Absolute
Temperaturen deshalb als Niveau unter diesen Annahmen lesen, nicht als
Vorhersage.

---

## Die Leistungskette

Fast alle Tabellen rechnen mit derselben Kette. Einmal hier, damit man sie
nicht in jeder Datei nachschlagen muss:

    P_ohm   = (1 − eta_k) · P_in              ohmscher Verlust in den Metallteilen
    P_wand  = eta_k · f_wand · P_in           Waermeeintrag in die Glaswand
    P_plasma= eta_k · P_in                    was im Plasma landet
    I_Spule = I_ref · sqrt(P_ohm / P_met_ref) Spulenstrom, Amplitude

mit `I_ref` = 5 A Amplitude als Referenzstrom der Feldloesung und
`P_met_ref` als dem bei diesem Referenzstrom gemessenen Metallverlust. Das
Modell ist linear, deshalb genuegt die Wurzelskalierung und es braucht keinen
eigenen Lauf je Leistungsstufe.

**Amplitude oder Effektivwert?** Beide kommen vor, der Faktor ist Wurzel
zwei. Die Tabellen fuehren beide Spalten (`I_spule_Aamp`, `I_spule_Aeff`).
In den Abbildungen gilt: Abbildung 03 und 10 tragen den Effektivwert auf,
Abbildung 12, 13 und 15 die Amplitude. Die Achsenbeschriftung sagt es jeweils
(`I` gegen `Î`).

---

## Dateien in diesem Ordner

| Datei | Inhalt | Original |
|---|---|---|
| `geometrie_v11_parameterliste.txt` | 37 benannte Masse und Werkstoffkennwerte, direkt in COMSOL ladbar | `COMSOL/rfn_parameter_v11.txt` |
| `geometrie_v11_beschreibung.md` | Herleitung von v11 aus v10, Gebiete, Kontaktflaechen, Netzhinweise | `COMSOL/rfn-geometrie-v11-comsol.md` |
| `comsol_briefing_september_2026.md` | aelteres Briefing, Stand 30.09.2026 — beschreibt den Modellstand **vor** v11 | `COMSOL/rfn_comsol_briefing.md` |

Das Briefing ist als Zeitdokument abgelegt. Seine Zahlenwerte sind
ueberholt, seine Beschreibung der Modellierungsentscheidungen und der
Validierung gegen die Handrechnungen gilt weiter.
