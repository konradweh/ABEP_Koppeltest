# Tabellen zum Betriebspunkt 4 MHz / 150 W

Beide Dateien sind tabulatorgetrennt, Kommentarzeilen beginnen mit `#`, und
beide tragen ihre Erlaeuterung bereits als Kopf in sich.

Gemeinsam: Geometrie **v11**, neues Design mit **Aluminium-Unterring**,
`f` = 4 MHz, `P_in` = 150 W, Luft bei 0,02 mbar. Waermepfade `h_anb` = 2000
W/(m^2 K), `h_kont` = 500 W/(m^2 K), `k_tr` = `k_st` = 160 W/(m K),
`f_wand` = 0,22.

---

## `bauteiltemperaturen_4MHz_150W_einzellauf.txt`

| | |
|---|---|
| Original | `rfn_04_thermik_4mhz_wegb.txt` |
| Stand | 07.11.2026 |
| Herkunft | COMSOL Studie 3, Lauf vom **06.11.2026, 13:43 Uhr** |
| Gehoert zu | keiner Abbildung mehr — Beleg und Vergleichswert |

Der **erste verifizierte Thermiklauf nach der Loeserreparatur**. Damit hat
dieser Lauf historischen Wert: er ist der Punkt, ab dem die Thermikergebnisse
belastbar sind.

> **Abbildung 08 kommt nicht mehr aus dieser Datei.** Sie liest inzwischen
> die entsprechende Zeile aus dem spaeteren 41-Punkt-Sweep, damit Bild und
> Folientabelle dieselbe Quelle haben. Die beiden Quellen unterscheiden sich
> um **ein bis vier Kelvin**. Diese Datei bleibt daneben liegen, damit die
> Abweichung nachvollziehbar ist und nicht irgendwann jemand ueber zwei
> leicht verschiedene Zahlenreihen stolpert.

Spalten: `Bauteil`, `T_max_K`, `T_mittel_K`, `T_max_C`, `T_mittel_C` —
Temperaturen also in **beiden** Einheiten, anders als in der Sweeptabelle,
die nur Grad Celsius fuehrt.

Der Dateikopf nennt zusaetzlich `eta_k` = 0,8800 und `P_met_ref` = 1,9732 W
als die beiden Werte, mit denen die Waermelast angesetzt wurde — hier
korrekt aus dem EM-Ergebnis, anders als spaeter im Nachtsweep.

Der Hinweis auf den Schmelzpunkt des Weichlots Sn60Pb40 bei 183 Grad Celsius
im Dateikopf ist **ueberholt**: die Spulenenden werden inzwischen
hartgeloetet.

---

## `energiebilanz_thermikmodell_4MHz_150W.txt`

| | |
|---|---|
| Original | `rfn_05_energiebilanz_4mhz.txt` |
| Stand | 07.11.2026 |
| Herkunft | Volumen- und Flaechenintegrale auf der Loesung von Studie 3 vom 06.11. |
| Gehoert zu | Abbildung 09 |

Die Schliessprobe des Thermikmodells. Format: `Posten` / `Richtung` / `P_W`,
mit `Richtung` aus `hinein` und `hinaus` sowie Summenzeilen dazwischen.

Die Posten im Einzelnen:

| Richtung | Posten | Leistung |
|---|---|---|
| hinein | Glasinnenwand (`P_wand`) | 29,040 W |
| hinein | Spule, Volumenverlust | 14,431 W |
| hinein | Metallraender, Oberflaechenverlust | 3,571 W |
| hinein | Blende, Volumenverlust | 0,037 W |
| **hinein** | **Summe** | **47,079 W** |
| hinaus | Konvektion am Unterring (`h_anb`) | 36,536 W |
| hinaus | Strahlung und Rest | der Rest |

**Die unabhaengige Probe**, die diese Tabelle wertvoll macht: der
Metallverlust allein ergibt 14,431 + 3,571 = 18,002 W gegen den analytischen
Wert `P_ohm` = (1 − 0,88)·150 W = 18,000 W. Abweichung **0,01 Prozent**.
Feldloesung und Thermikmodell sind damit konsistent gekoppelt.

Posten unter 0,1 W sind in Abbildung 09 weggelassen, in der Tabelle stehen
sie.
