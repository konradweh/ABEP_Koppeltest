# Tabellen zur Analytik von Stossfrequenz und Optimum

Nur eine Datei, dafuer eine fremde. Dieser Ordner enthaelt als einziger
**keine** COMSOL-Ergebnisse, sondern eine eigene Python-Rechnung auf
Literaturdaten.

---

## `lxcat_querschnitte_n2_o2_rohexport.txt`

| | |
|---|---|
| Original | `LXCat_CrossSectionData_N2_O2.txt` (in `Documents/Python utilities/LXCat/`) |
| Abgerufen | 07.11.2026 |
| Herkunft | LXCat-Datenbank, www.lxcat.net |
| Format | **unveraenderter LXCat-Export**, kein eigenes Format |
| Gehoert zu | Abbildungen 19, 20, 21 |

Impulsuebertragungsquerschnitte von Stickstoff und Sauerstoff. Der Export
ist unangetastet uebernommen, mitsamt dem mehrseitigen LXCat-Kopf, der das
Blockformat und die Zitierpflichten erklaert. **Nicht bearbeiten** — die
Parserfunktion `lxcat_parse.py` adressiert die Datenbloecke ueber ihre
Zeilennummern.

### Zitierpflicht

LXCat verlangt, dass jede verwendete Datenbank einzeln genannt wird. Im
Export aufgefuehrt sind Biagi, IAA, IST-Lisbon, Itikawa, Morgan, MuroranIT,
SIGLO und TRINITI, jeweils mit dem Abrufdatum 7. November 2026. Der genaue
Wortlaut steht oben in der Datei.

### Welche Bloecke tatsaechlich benutzt werden

Nicht alles im Export wird ausgewertet. Die Auswahl steht in
`nu_m_maxwell.py` in der Konstanten `SELECT`, adressiert ueber die
Startzeile des jeweiligen Blocks:

| Spezies | Datensatz | Art |
|---|---|---|
| N2 | Biagi | elastisch |
| N2 | IAA (aus Integral), IAA (aus Residual) | elastisch |
| N2 | Itikawa, SIGLO | elastisch |
| N2 | IST-Lisbon, Morgan, TRINITI | effektiv |
| O2 | Biagi | elastisch |
| O2 | IAA (aus Residual), IAA (aus Integral) | elastisch |
| O2 | Itikawa, MuroranIT, TRINITI | elastisch |
| O2 | IST-Lisbon, Morgan | effektiv |

**elastisch (EL)** meint den rein elastischen
Impulsuebertragungsquerschnitt, **effektiv (EF)** den totalen, also
elastische Impulsuebertragung plus Summe aller inelastischen Prozesse. Die
beiden Arten sind nicht gegeneinander austauschbar; Abbildung 20 zeigt
jeweils eine Kurve pro Art.

### Festgehaltene Groessen der Auswertung

Diese Werte stehen nicht in der Datei, sondern in `nu_m_maxwell.py`, und
gelten fuer alle drei Abbildungen dieses Ordners:

| Groesse | Wert | Konstante im Code |
|---|---|---|
| Gas | Luft, 79 % N2 / 21 % O2 | — |
| Druck | 0,02 mbar = 2,0 Pa | `P_PA` |
| Gastemperatur | 430 K | `TGAS` |
| Elektronentemperatur | 4,5 eV, Maxwell-Verteilung | `TE_EV` |
| Teilchendichte | `n_g` = `P_PA` / (`k_B` · `TGAS`) | `N_G` |

Die Teilchendichte ist keine unabhaengige Angabe, sie folgt aus Druck und
Gastemperatur. Deshalb steht sie bewusst nicht in den Bildfusszeilen.

### Was daraus gerechnet wird

Die Maxwell-gemittelte Stossfrequenz `nu_m`, daraus die Guetekurve
`omega^1,5 · g(omega)` und deren Maximum. Das `omega^1,5` traegt den
Skineffekt mit `alpha` = 0,5 hinein. Fuer Luft ergibt sich ein Optimum von
**14,5 bis 19 MHz**, je nach Querschnittsdatensatz.

Die Spanne ist das eigentliche Ergebnis. Sie ist der Grund, warum die
Optimumsfrequenz in dieser Arbeit als Bereich und nicht als Einzelwert
angegeben wird, und sie ordnet die numerischen 15,1 MHz aus der
COMSOL-Reihe (siehe `../../01_EM_Kopplung_und_Verluste/Tabellen/`
`modellkennwerte_und_validierung.txt`) richtig ein: der Wert liegt mitten in
der Spanne, die allein schon aus der Unsicherheit der Literaturdaten folgt.

### Keine abgeleitete Ergebnistabelle

Die Zwischenergebnisse (`nu_m` je Datensatz, `f_opt` je Datensatz) werden im
Skript gerechnet und direkt geplottet, aber **nicht als Datei
herausgeschrieben**. Wer die Zahlen braucht, muss `nu_m_plots.py` laufen
lassen oder `nu_m_sens.py` / `nu_m_sigmap.py` im selben Ordner benutzen.
