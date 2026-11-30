# Woher die acht sigma_p kommen, und was daran unsicher ist

Stand 12.11.2026. Rekonstruktion und Prüfung der Plasmaleitfähigkeiten, die
in der Frequenzreihe verwendet wurden.

## Es gibt kein einzelnes sigma_p

Die Plasmaleitfähigkeit ist eine Funktion der Frequenz, und genau diese
Frequenzabhängigkeit erzeugt das Optimum. Jede Zeile des Sweeps hat ihr
eigenes `sigma_p`, fest gepaart mit ihrem `f0`. Deshalb war der Sweep auf
`Festgelegte Kombinationen` gestellt und nicht auf `Alle Kombinationen`.

## Die Rechenkette

```
n_g      = p / (k * T_g)                      Gasdichte
v_e      = sqrt(8 k T_e / (pi m_e))           mittlere Elektronengeschwindigkeit
nu_m     = n_g * sigma_m * v_e                Stossfrequenz
omega_pe^2 = n_e e^2 / (eps0 m_e)             Plasmafrequenz zum Quadrat

Re sigma_p = eps0 * omega_pe^2 * nu_m / (omega^2 + nu_m^2)
```

Mit den Plasmaparametern aus den Messdaten bei 0,02 mbar, also
`n_e` = 3,5e17 m⁻³, `T_e` = 4,5 eV und `T_g` = 430 K:

```
n_g       = 3,37e20 1/m^3
v_e       = 1,42e6 m/s
omega_pe  = 3,34e10 1/s,  also f_pe = 5,31 GHz
```

## Die Prüfung

Aus zwei Randpunkten der verwendeten Tabelle lässt sich `nu_m` zurückrechnen.
Ergebnis: `nu_m` = 5,64e7 1/s, entsprechend 8,98 MHz, und ein
Gleichstromwert `sigma_DC` = 172 S/m. Damit reproduziert die Drude-Formel
alle acht Werte:

```
 f [MHz]   verwendet   Formel    Abweichung
   2.00       164      164.0      +0.0 %
   3.00       155      154.9      -0.1 %
   4.00       144      143.6      -0.3 %
   6.00       120      119.0      -0.8 %
  10.00        78       76.9      -1.5 %
  13.56        54       52.5      -2.8 %
  27.12        18       17.0      -5.5 %
  40.68         8        8.0      +0.0 %
```

Die Abweichungen stammen aus der Rundung auf ganze Zahlen in der
Parameterliste. Bei 27,12 MHz kostet das 5,5 Prozent, weil 17,0 auf 18
gerundet wurde.

**Hinter allen acht Werten steht also genau eine unsichere Zahl, nämlich
`nu_m`.** Das ist dieselbe Größe, die im geschlossenen Ausdruck für das
Optimum steht, und deshalb funktioniert dieser Ausdruck überhaupt.

Der implizierte Stossquerschnitt ist `sigma_m` = 1,18e-19 m², also
11,8 Å². Das ist ein plausibler Wert für Stickstoff bei 4,5 eV, aber er ist
ein Literaturmittel und keine Rechnung.

## Empfindlichkeiten

```
nu_m     proportional zu   p,  sigma_m,  sqrt(T_e),  1/T_g
f_opt    proportional zu   nu_m
sigma_DC proportional zu   n_e  und  1/nu_m
```

Die Elektronendichte geht also nur in die Höhe der Kurve ein, nicht in die
Lage des Optimums. Druck, Stossquerschnitt, Elektronen- und Gastemperatur
verschieben dagegen das Optimum direkt.

## Zwei Verbesserungen

**Erstens, `sigma_p` als Ausdruck statt als Liste.** Beide Größen lassen sich
als Parameter schreiben, die `f0` folgen:

```
om        2*pi*f0
nu_m      5.64e7[1/s]
om_pe2    n_e*e_const^2/(epsilon0_const*me_const)
sigma_p   epsilon0_const*om_pe2*nu_m/(om^2 + nu_m^2)
epsr_p    1 - om_pe2/(om^2 + nu_m^2)
```

Dann muss `sigma_p` im Sweep nicht mehr als eigene Zeile mitgeführt werden,
es folgt automatisch aus `f0`. Das entfernt eine ganze Klasse von
Buchhaltungsfehlern, dieselbe, die bei `P_met_ref` zugeschlagen hat, und es
beseitigt die Rundungsverluste.

**Zweitens, der Imaginärteil.** Die Drude-Leitfähigkeit ist komplex. Der
Imaginärteil beschreibt die Trägheit der Elektronen und damit das
Abschirmverhalten:

```
 f [MHz]   Re sigma   Im sigma   |Im/Re|   eps_r,Plasma
   2.00      164         36         0.22     -333000
   4.00      144         64         0.45     -292000
  10.00       78         86         1.11     -156000
  13.56       54         79         1.51     -107000
  27.12       18         51         3.02      -34600
  40.68        8         36         4.53      -16300
```

**Oberhalb von etwa 9 MHz ist der Imaginärteil größer als der Realteil.** Wird
im Modell nur eine reelle Leitfähigkeit vergeben und die relative
Permittivität auf eins belassen, fehlt dieser Anteil vollständig.

Sichtbar wird das an der Eindringtiefe:

```
 f [MHz]   aus sigma allein   volle Antwort (c/omega_pe)
   4.00        20.8 mm               9.0 mm
  13.56        18.7 mm               9.0 mm
  40.68        27.7 mm               9.0 mm
```

Mit reeller Leitfähigkeit wächst die Eindringtiefe oberhalb von 10 MHz wieder
an, weil `sigma_p` schneller fällt als `omega` steigt. Mit der vollen Antwort
bleibt sie bei rund 9 mm, weil dann die Trägheit und nicht die Stossreibung
die Abschirmung bestimmt.

**Offen und zu prüfen:** welche relative Permittivität trägt das Plasmagebiet
im Modell? Steht dort 1, fehlt der Imaginärteil, und das betrifft genau die
obere Hälfte des Frequenzbereichs, also denselben Bereich, in dem auch die
numerische Empfindlichkeit zunimmt.

Die Richtung der Korrektur lässt sich ohne Rechnung nicht angeben: stärkere
Abschirmung drängt den Strom in eine dünnere Randschicht, was die
Verlustleistung je Stromstärke erhöht, zugleich aber die eingekoppelte
Gesamtleistung verändert. Das muss gerechnet werden.
