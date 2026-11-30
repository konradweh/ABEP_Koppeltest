# Thermische Frequenzreihe: Ergebnis

Stand 10.11.2026. Auswertung der 33 gültigen Zeilen aus dem 41-Punkt-Sweep,
Studie 3 in `Spule_test_15_thermik.mph`. Alle Zeilen in Weg-B-Konfiguration:
Aluminium-Unterring, `k_tr` = 160, `k_st` = 160, `h_anb` = 2000 W/(m²K),
`f_wand` = 0,22. Daten in `rfn_09_thermik_sweep33.txt` und
`rfn_10_grenzleistung_weichlot.txt`.

## Die Antwort auf die Aufgabenstellung

Maximaltemperaturen bei 150 W Spulenleistung, in Grad Celsius:

```
f [MHz]         2      3      4      6     10   13.56  27.12  40.68
Spule         445.3  381.1  342.3  299.6  271.8  267.2  278.3  303.2
Glas          294.1  276.7  272.1  268.9  266.9  266.3  265.9  266.3
Ring oben     192.0  161.1  145.3  130.6  121.9  120.0  121.6  127.7
Dichtring     112.3  101.6   96.3   91.5   88.7   88.1   88.6   90.6
```

**Die Spulentemperatur hat ein Minimum bei 13,56 MHz.** Von 2 MHz bis dorthin
fällt sie um 178 K, darüber steigt sie wieder. Das Minimum liegt genau dort,
wo auch der ohmsche Restverlust minimal wird, und das ist kein Zufall: die
Spule hat praktisch keinen Wärmepfad, ihre Temperatur folgt deshalb direkt
ihrer eigenen Verlustleistung.

Das Glas ist dagegen fast unempfindlich, 294 auf 266 °C über eine ganze
Dekade. Es sieht im Wesentlichen `P_wand`, und die ändert sich über den
Frequenzbereich kaum, weil der steigende Kopplungsgrad und die konstante
Eingangsleistung sich gegenseitig fast aufheben.

## Der eigentlich interessante Befund

Aus der Leistungsleiter, lineare Interpolation auf 183 °C, den Schmelzpunkt
des Weichlots Sn60Pb40 an den Spulenenden:

```
f [MHz]      zulaessige Spulenleistung     zugehoeriger Strom (Amplitude)
  3                 unter 40 W                   unter 9.7 A
  4                      45.5 W                       8.28 A
 13.56                   76.9 W                       5.54 A
 27.12                   71.1 W                       4.63 A
 40.68                   60.4 W                       4.27 A
```

**Der Wechsel von 4 auf 13,56 MHz verdoppelt die nutzbare Leistung fast.** Das
ist die stärkere Aussage als die Temperaturkurve selbst, weil sie direkt in
einen Betriebsparameter übersetzt.

Gleichzeitig steht dort unübersehbar: der Auslegungsfall von 150 W ist mit der
jetzigen Lötstelle bei **keiner** Frequenz erreichbar. Entweder bekommt die
Spule einen Wärmepfad, oder die Verbindung an den Spulenenden muss anders
ausgeführt werden, hartgelötet, gecrimpt oder geschweißt.

## Wiederholprobe

Die fünf Punkte bei 150 W tauchen im Sweep doppelt auf, einmal im
Frequenzblock und einmal am oberen Ende der Leistungsleiter. Die Werte sind
auf alle ausgegebenen Stellen identisch. Der Sweep ist also reproduzierbar und
die Zeilen sind nicht vertauscht.

## Grenzen dieser Zahlen

Die Interpolation auf 183 °C ist linear zwischen den gerechneten Stützstellen.
Zwischen 60 und 90 W krümmt die Strahlung die Kurve leicht nach unten, die
angegebenen Grenzleistungen sind also eher etwas zu niedrig, nicht zu hoch.

`h_anb` = 2000 W/(m²K) bleibt die größte Einzelunsicherheit. Sie betrifft die
Spule allerdings am wenigsten von allen Bauteilen, weil deren Wärme ohnehin
nicht über den Unterring abfließt.

Die Ist-Zustand-Reihe fehlt weiterhin, siehe `rfn-sweep41-befund.md`.

## Was in die Präsentation gehört

Abbildung 10 (Temperatur über Frequenz) und Abbildung 12 (Grenzleistung). Die
Temperaturkurve zeigt den Effekt, die Grenzleistung zeigt, was er wert ist.
Abbildung 11 (Temperatur über Spulenstrom) ist die Form, in der die Betreuerin
es sehen wollte, und gehört daneben.
