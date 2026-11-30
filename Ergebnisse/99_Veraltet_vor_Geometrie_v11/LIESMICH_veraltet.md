# Veraltet: Feldbilder aus der Zeit vor Geometrie v11

> **Diese Bilder zeigen eine Geometrie, die es nicht mehr gibt.** Sie liegen
> hier, damit sie nicht versehentlich fuer aktuell gehalten werden, und weil
> sie als Zeitdokument und zur Veranschaulichung des Proximity-Effekts
> weiterhin brauchbar sind. Fuer die Ausarbeitung muessen sie **neu
> gerendert** werden.

---

## Warum sie nicht mehr gelten

Die Bilder stammen vom **30.09.2026**, aus dem Modell `Spule_test_10.mph`
mit elf Gebieten. Am 23.10.2026 wurde die untere Aufnahme neu konstruiert
(Geometrie v11, zwoelf Gebiete):

- Ring_unten aus Aluminium, Isolierring, axialer Dichtring und Wellenfeder
  gibt es nicht mehr
- GFK-Traeger, Edelstahlring, Klemmring und flacher O-Ring sind neu
- die Kontaktflaechen haben sich grundlegend geaendert, und damit das
  gesamte Waermeabflussverhalten

Glas, Spule, Vakuumkugel und Abdeckblech sind unveraendert. Das
**Verlustdichtebild** bleibt deshalb qualitativ aussagekraeftig — der
Proximity-Effekt in der Spule haengt nicht an der unteren Aufnahme. Das
**Temperaturbild** dagegen ist auch qualitativ ueberholt, weil die
Waermesenke eine andere ist.

Dazu kommt: diese Laeufe liegen **vor der Loeserreparatur**. Der erste
verifizierte Thermiklauf ist der vom 06.11.2026, 13:43 Uhr.

---

## Die Dateien

| Datei | Was es ist | Original |
|---|---|---|
| `verlustdichtefeld_4MHz_geometrie_vor_v11_20260930.png` | Verlustdichte im Schnitt, zeigt den Proximity-Effekt | `COMSOL/verlustdichte_20260930_151914.png` |
| `temperaturfeld_4MHz_geometrie_vor_v11_20260930.png` | Temperaturfeld im Schnitt | `COMSOL/temperatur_20260930_151959.png` |
| `verlustdichtefeld_detail_spulenstaebe_vor_v11.png` | Nahaufnahme der Spulenstaebe | `Praesentation/img/verlustdichte_closeup.png` |

Es sind **direkte Bildschirmexporte aus COMSOL**, keine Plots aus einem
Skript. Entsprechend gibt es keine Datendatei dazu und keine Fusszeile mit
den festgehaltenen Groessen; die Farbskala steht im Bild selbst.

Die beiden ersten tragen im Originalnamen einen Zeitstempel
(`20260930_1519xx`), der den Exportzeitpunkt nennt. Dieselben Bilder liegen
zusaetzlich unter den Namen `temperatur.png` und `verlustdichte.png` in
`Praesentation/img/` und werden von den aelteren Folien eingebunden.

---

## Betriebspunkt, soweit rekonstruierbar

| | |
|---|---|
| Frequenz | 4 MHz |
| Modell | `Spule_test_10.mph` |
| Geometriestand | vor v11, elf Gebiete |
| Exportdatum | 30.09.2026 |
| Loeserstand | **vor** der Reparatur |

Weitere festgehaltene Groessen sind nicht dokumentiert. Der Kontext steht
in `../00_Modelle_und_Geometrie/comsol_briefing_september_2026.md`, das vom
selben Tag stammt und die damaligen Kernzahlen nennt
(Spulenwiderstand, Induktivitaet, Spulentemperatur, Glastemperatur) sowie
die Validierung gegen die Handrechnungen beschreibt.
