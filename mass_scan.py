"""
Massenspektrometer-Scan GUI  (Version 2)
========================================
Abhängigkeiten:
    pip install nidaqmx pyvisa numpy matplotlib

Hardware:
  - BNC-2090A via NI-DAQ  → Magnet-Control-Voltage (AO) + Gaussmeter (AI)
  - Picoamperemeter        → GPIB-USB (pyvisa)

Start:
    python mass_scan.py           # mit Hardware (Simulation nur, wenn Treiber fehlen)
    python mass_scan.py --sim     # Simulationsmodus erzwingen

Vor dem ersten Einsatz anpassen:  V_MIN / V_MAX / RAMP_RATE_V_S  (unten).

Neu gegenüber Version 1 (mass_scan.txt)
---------------------------------------
Segment-Scan
  * Tab „Scan-Plan“: beliebig viele Segmente (Start, Ende, Schritt,
    Messungen/Punkt). Um erwartete Peaks fein, dazwischen grob.
  * Automatische Planerzeugung aus der Peaktabelle (Rand, Fein-/Grobschritt,
    Messungen fein/grob) mit Anzeige der Zeitersparnis.
  * Geplante Messpunkte werden im Spektrum als Striche an der x-Achse gezeigt.
  * Pläne als JSON speichern/laden.
Sicherheit
  * Spannungsgrenzen V_MIN/V_MAX, Rampe statt Sprung bei großen Änderungen.
  * „Programm beenden“ während des Scans wartet, bis der Magnet auf 0 V ist.
  * Bedienelemente sind während des Scans gesperrt.
Daten
  * CSV wird Punkt für Punkt geschrieben (kein Datenverlust bei Fehler/Absturz),
    mit allen Scan-Parametern als Kopfzeilen und Status am Ende.
  * B-Feld vor UND nach der Strommessung (Spalte B_drift_V), I_sem zusätzlich.
  * Gaussmeter: hardware-getaktete Messung über ganze 50-Hz-Perioden.
  * Keithley-Überlauf (9.9E37) wird erkannt und nicht mitgemittelt.
Fehlerkorrekturen
  * „Fast (0.01 NPLC)“ wurde als 1 NPLC ausgeführt.
  * Abbruch wurde als „Fertig“ gemeldet; bei Fehler wurde nichts gespeichert.
  * Klick auf Dateiname vor dem ersten Scan stürzte ab.
  * Tk-Variablen wurden aus Worker-Threads gelesen.
  * Eingabefelder wurden beim Tippen umformatiert.
Komfort / Physik
  * Restzeit-Anzeige während des Scans, längere Einschwingzeit für 1. Punkt,
    optionale Vorkonditionierung des Magneten und Zero-Korrektur.
  * Peaks für nicht tabellierte Energien ∝ √E skaliert, optionale m/q-Achse.
  * Plot wird inkrementell und gedrosselt aktualisiert (schnell auch bei
    tausenden Punkten).
"""

import sys
import os
import re
import json
import time
import queue
import threading
import datetime
import subprocess
import traceback
from dataclasses import dataclass, asdict
from pathlib import Path

import tkinter as tk
from tkinter import ttk, messagebox, filedialog

import numpy as np
import matplotlib
matplotlib.use("TkAgg")
from matplotlib.figure import Figure
from matplotlib.collections import LineCollection
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


# ── Simulationsmodus ──────────────────────────────────────────────────────────
SIMULATE = ("--sim" in sys.argv) or os.environ.get("MASS_SCAN_SIM") == "1"

try:
    import nidaqmx
    import nidaqmx.system
    from nidaqmx.constants import TerminalConfiguration, AcquisitionType
except ImportError:
    nidaqmx = None
    if not SIMULATE:
        print("nidaqmx nicht gefunden – Simulationsmodus aktiv")
    SIMULATE = True

try:
    import pyvisa
except ImportError:
    pyvisa = None
    if not SIMULATE:
        print("pyvisa nicht gefunden – Simulationsmodus aktiv")
    SIMULATE = True


# ═══════════════════════════════════════════════════════════════════════════════
#  Sicherheits- und Hardware-Parameter   (AN DIE ANLAGE ANPASSEN!)
# ═══════════════════════════════════════════════════════════════════════════════

V_MIN = 0.0            # kleinste erlaubte Magnet-Steuerspannung (V)
V_MAX = 10.0           # größte erlaubte Magnet-Steuerspannung (V)  ← Netzgerät!
RAMP_RATE_V_S = 0.5    # Rampgeschwindigkeit für große Sprünge (V/s)
RAMP_STEP_V = 0.01     # Schrittweite der Rampe (V)
MAX_JUMP_V = 0.05      # Sprünge bis zu dieser Größe werden direkt gesetzt (V)
MIN_STEP_V = 0.0005    # kleinste Schrittweite (≈ 1–2 LSB bei 16 bit / ±10 V)
MAX_POINTS = 20000     # Obergrenze Messpunkte pro Scan
QUIT_TIMEOUT_S = 60.0  # so lange wartet „Beenden“ auf das Herunterfahren

LINE_FREQ_HZ = 50.0    # Netzfrequenz
GAUSS_RATE_HZ = 1000.0  # Abtastrate Gaussmeter
GAUSS_PERIODS = 5       # Mittelung über ganze Netzperioden → 50 Hz fällt heraus
GAUSS_SAMPLES = int(round(GAUSS_RATE_HZ * GAUSS_PERIODS / LINE_FREQ_HZ))
GAUSS_RETRIES = 5       # Wiederholungen bei Ressourcenkonflikt (vacuum_monitor)
GAUSS_RETRY_DELAY_S = 0.3

PICO_OVERHEAD_S = 0.01  # GPIB-Overhead je Strommessung (für Zeitschätzung)
PICO_OVERFLOW_A = 1e30  # Keithley meldet Überlauf als ±9.9E37

DRAW_INTERVAL_S = 0.25  # Plot höchstens 4× pro Sekunde neu zeichnen

SPEED_OPTIONS = {       # Anzeige → NPLC
    "Fast   (0.01 NPLC)": 0.01,
    "Medium (1 NPLC)": 1.0,
    "Slow   (10 NPLC)": 10.0,
}


# ═══════════════════════════════════════════════════════════════════════════════
#  Farb- und Style-Konstanten
# ═══════════════════════════════════════════════════════════════════════════════

BG = "#f0f4f8"
BG2 = "#ffffff"
BG3 = "#e8edf2"
ACCENT = "#1d6fcf"
ACCENT2 = "#16a34a"
WARN = "#dc2626"
ORANGE = "#c2410c"
TEXT = "#1a202c"
TEXT_DIM = "#64748b"
BORDER = "#cbd5e1"

FONT_MONO = ("Courier New", 10)
FONT_UI = ("Segoe UI", 10)
FONT_HEAD = ("Segoe UI", 9, "bold")
FONT_SMALL = ("Segoe UI", 8)


# ═══════════════════════════════════════════════════════════════════════════════
#  Peaktabelle
# ═══════════════════════════════════════════════════════════════════════════════
# { Energie_eV: [ (Label, m/q in u/e, U_min_V, U_max_V, Farbe), ... ] }
PEAK_DB = {
    1400: [
        ("O₂⁺",  32, 0.990, 1.021, "#f97316"),
        ("NO⁺",  30, 0.980, 0.990, "#a855f7"),
        ("N₂⁺",  28, 0.940, 0.965, "#60a5fa"),
        ("O⁺",   16, 0.710, 0.740, "#34d399"),
        ("N⁺",   14, 0.670, 0.700, "#f87171"),
        ("O²⁺",   8, 0.510, 0.540, "#fbbf24"),
        ("N²⁺",   7, 0.480, 0.505, "#e879f9"),
        ("Ar⁺",  40, 1.125, 1.145, "#38bdf8"),
        ("Ar²⁺", 20, 0.800, 0.830, "#fb923c"),
    ],
}
PEAK_ENERGIES = sorted(PEAK_DB.keys())

SIM_INTENSITIES = {
    "N₂⁺": 1.00, "O₂⁺": 0.80, "NO⁺": 0.45, "N⁺": 0.30, "O⁺": 0.25,
    "N²⁺": 0.12, "O²⁺": 0.10, "Ar⁺": 0.60, "Ar²⁺": 0.20,
}


def peaks_for_energy(energy):
    """Peaks für eine Strahlenergie.

    Tabellierte Energien werden direkt zurückgegeben. Für andere Energien
    wird von der nächstgelegenen tabellierten Energie mit U ∝ √E skaliert
    (gilt, solange der Magnet nicht sättigt).
    Rückgabe: (peaks, e_ref) – e_ref ist None, wenn nicht skaliert wurde.
    """
    if not PEAK_DB or energy is None or energy <= 0:
        return [], None
    if energy in PEAK_DB:
        return list(PEAK_DB[energy]), None
    e_ref = min(PEAK_ENERGIES, key=lambda e: abs(e - energy))
    f = float(np.sqrt(energy / e_ref))
    return [(lbl, mq, a * f, b * f, c) for lbl, mq, a, b, c in PEAK_DB[e_ref]], e_ref


def fit_mq_constant(energy):
    """Fit U_mitte = k · √(m/q · E) durch den Ursprung über alle Peaks."""
    peaks, _ = peaks_for_energy(energy)
    if not peaks:
        return None
    u = np.array([(a + b) / 2 for _, _, a, b, _ in peaks])
    x = np.sqrt(np.array([mq for _, mq, _, _, _ in peaks], float) * energy)
    return float(np.dot(u, x) / np.dot(x, x))


def sim_spectrum(voltage, energy_eV=1400):
    """Simuliertes Massenspektrum (Strom in A) aus der Peaktabelle."""
    peaks, _ = peaks_for_energy(energy_eV)
    baseline = 2e-10
    signal = baseline
    for label, _, u_min, u_max, _ in peaks:
        u_mid = (u_min + u_max) / 2
        sigma = max((u_max - u_min) / 2.0, 0.003)
        amp = SIM_INTENSITIES.get(label, 0.3) * 8e-9
        signal += amp * np.exp(-0.5 * ((voltage - u_mid) / sigma) ** 2)
    return max(0.0, signal + np.random.normal(0, baseline * 0.3))


# ═══════════════════════════════════════════════════════════════════════════════
#  Scan-Plan: Segmente → Messpunkte
# ═══════════════════════════════════════════════════════════════════════════════

@dataclass
class Segment:
    start: float    # V
    end: float      # V
    step: float     # V
    n_meas: int     # Strommessungen pro Punkt


def parse_float(text, name, lo=None, hi=None):
    try:
        v = float(str(text).strip().replace(",", "."))
    except ValueError:
        raise ValueError(f"{name}: „{text}“ ist keine Zahl") from None
    if not np.isfinite(v):
        raise ValueError(f"{name}: ungültiger Wert")
    if lo is not None and v < lo - 1e-12:
        raise ValueError(f"{name} muss ≥ {lo:g} sein")
    if hi is not None and v > hi + 1e-12:
        raise ValueError(f"{name} muss ≤ {hi:g} sein")
    return v


def parse_int(text, name, lo=None, hi=None):
    v = parse_float(text, name, lo, hi)
    if abs(v - round(v)) > 1e-9:
        raise ValueError(f"{name} muss eine ganze Zahl sein")
    return int(round(v))


def validate_segment(s, nr=None):
    tag = f"Segment {nr}: " if nr is not None else ""
    if not s.step > 0:
        raise ValueError(f"{tag}Schrittweite muss > 0 sein")
    if s.step < MIN_STEP_V - 1e-12:
        raise ValueError(f"{tag}Schrittweite < {MIN_STEP_V:g} V (unter DAQ-Auflösung)")
    if s.end < s.start:
        raise ValueError(f"{tag}Ende ({s.end:g} V) < Start ({s.start:g} V)")
    if s.start < V_MIN - 1e-9 or s.end > V_MAX + 1e-9:
        raise ValueError(f"{tag}{s.start:g}–{s.end:g} V liegt außerhalb der "
                         f"Grenzen {V_MIN:g}–{V_MAX:g} V")
    if not 1 <= s.n_meas <= 1000:
        raise ValueError(f"{tag}Messungen/Punkt muss zwischen 1 und 1000 liegen")
    if (s.end - s.start) / s.step > MAX_POINTS:
        raise ValueError(f"{tag}zu viele Punkte (> {MAX_POINTS})")


def segment_points(s):
    """Punkte eines Segments; das Segmentende wird immer mitgemessen."""
    n = int(np.floor((s.end - s.start) / s.step + 1e-9))
    pts = s.start + s.step * np.arange(n + 1)
    if s.end - pts[-1] > 1e-9:
        pts = np.append(pts, s.end)
    return pts


def build_plan(segments):
    """Vereinigt alle Segmente zu einer aufsteigenden Punktliste [(U, n_meas)].

    Überlappende/angrenzende Punkte werden zusammengefasst, dabei gilt die
    größere Messanzahl. Es wird immer aufsteigend gemessen (Hysterese!).
    """
    pts = {}
    for s in segments:
        for u in segment_points(s):
            key = round(float(u), 5)
            pts[key] = max(pts.get(key, 0), s.n_meas)
    plan = []
    for u in sorted(pts):
        n = pts[u]
        if plan and u - plan[-1][0] < MIN_STEP_V * 0.999:
            plan[-1] = (plan[-1][0], max(plan[-1][1], n))
            continue
        plan.append((u, n))
    if len(plan) > MAX_POINTS:
        raise ValueError(f"Scan-Plan hat {len(plan)} Punkte (max. {MAX_POINTS})")
    return plan


def auto_segments(peaks, lo, hi, fine, coarse, margin, n_fine, n_coarse):
    """Fein um jeden Peak (± Rand), grob dazwischen, alles in [lo, hi]."""
    iv = sorted((max(lo, a - margin), min(hi, b + margin))
                for _, _, a, b, _ in peaks
                if b + margin > lo and a - margin < hi)
    merged = []
    for a, b in iv:
        if merged and a <= merged[-1][1] + 1e-12:
            merged[-1][1] = max(merged[-1][1], b)
        else:
            merged.append([a, b])
    segs, cur = [], lo
    for a, b in merged:
        if a > cur + 1e-9:
            segs.append(Segment(round(cur, 5), round(a, 5), coarse, n_coarse))
        segs.append(Segment(round(a, 5), round(b, 5), fine, n_fine))
        cur = b
    if hi > cur + 1e-9:
        segs.append(Segment(round(cur, 5), round(hi, 5), coarse, n_coarse))
    return segs


# ── Zeitschätzung ─────────────────────────────────────────────────────────────
T_GAUSS_S = GAUSS_SAMPLES / GAUSS_RATE_HZ + 0.03


def t_read(nplc):
    return nplc / LINE_FREQ_HZ + PICO_OVERHEAD_S


def point_cost(n_meas, nplc, settle):
    """Geschätzte Zeit für einen Messpunkt (s)."""
    return settle + n_meas * t_read(nplc) + 2 * T_GAUSS_S


def ramp_time(dv):
    return abs(dv) / RAMP_RATE_V_S if abs(dv) > MAX_JUMP_V else 0.0


def scan_overhead(plan, settle_first, precond_v):
    if not plan:
        return 0.0
    t = settle_first + ramp_time(plan[0][0]) + ramp_time(plan[-1][0])
    if precond_v:
        t += 2 * ramp_time(precond_v)
    return t


def estimate_duration(plan, nplc, settle, settle_first, precond_v=None):
    if not plan:
        return 0.0
    t = sum(point_cost(n, nplc, settle) for _, n in plan) - settle
    return t + scan_overhead(plan, settle_first, precond_v)


def fmt_duration(secs):
    secs = int(round(max(0.0, secs)))
    m, s = divmod(secs, 60)
    h, m = divmod(m, 60)
    if h:
        return f"{h}h {m:02d}min {s:02d}s"
    if m:
        return f"{m}min {s:02d}s"
    return f"{s}s"


# ═══════════════════════════════════════════════════════════════════════════════
#  Hardware-Abstraktionsschicht
# ═══════════════════════════════════════════════════════════════════════════════

_RNG = np.random.default_rng()


class HardwareInterface:
    """Kapselt den gesamten Hardware-Zugriff. Wird nur im Scan-Thread benutzt."""

    def __init__(self, daq_device, ao_channel, ai_channel, gpib_address,
                 energy=1400.0):
        self.daq_device = daq_device
        self.ao_channel = ao_channel
        self.ai_channel = ai_channel
        self.gpib_address = gpib_address
        self.pico = None
        self.idn = ""
        self._own_pico = False
        self._ao_task = None
        self.u_now = 0.0          # Annahme: Magnet steht beim Start auf 0 V
        self.nplc = 1.0
        self.sim_energy = energy

    # ── Verbindung ───────────────────────────────────────────────────────────
    def connect(self, existing_inst=None):
        """Öffnet AO-Task und Picoamperemeter. Eine bereits offene
        pyvisa-Verbindung (aus „Connect“) wird wiederverwendet."""
        if SIMULATE:
            self.idn = "SIMULATION"
            return
        # AO-Task bleibt für den ganzen Scan offen (schneller als ein Task je
        # Schritt). min/max = Sicherheitsgrenzen → der Treiber weist alles
        # außerhalb zusätzlich ab.
        self._ao_task = nidaqmx.Task()
        self._ao_task.ao_channels.add_ao_voltage_chan(
            f"{self.daq_device}/{self.ao_channel}", min_val=V_MIN, max_val=V_MAX)
        if existing_inst is not None:
            self.pico = existing_inst
        else:
            rm = pyvisa.ResourceManager()
            self.pico = rm.open_resource(self.gpib_address)
            self._own_pico = True
            self.pico.timeout = 5000
            self.pico.write("*RST")
            time.sleep(0.5)
            self.idn = self.pico.query("*IDN?").strip()

    def disconnect(self):
        if self._ao_task is not None:
            try:
                self._ao_task.close()   # Ausgang behält den letzten Wert
            except Exception:
                pass
            self._ao_task = None
        if self._own_pico and self.pico is not None:
            try:
                self.pico.close()
            except Exception:
                pass
            self.pico = None

    # ── Magnet ───────────────────────────────────────────────────────────────
    def set_control_voltage(self, voltage):
        v = float(voltage)
        if not (V_MIN - 1e-9 <= v <= V_MAX + 1e-9):
            raise ValueError(f"Steuerspannung {v:.4f} V außerhalb "
                             f"{V_MIN:g}–{V_MAX:g} V – verweigert")
        if not SIMULATE:
            if self._ao_task is None:
                raise RuntimeError("AO-Task nicht geöffnet")
            self._ao_task.write(v)
        self.u_now = v

    def ramp_to(self, target, stop_event=None):
        """Fährt die Steuerspannung mit RAMP_RATE_V_S auf target.
        Kleine Sprünge (≤ MAX_JUMP_V) werden direkt gesetzt.
        Gibt False zurück, wenn die Rampe über stop_event abgebrochen wurde."""
        target = float(target)
        dv = target - self.u_now
        if abs(dv) <= MAX_JUMP_V:
            self.set_control_voltage(target)
            return True
        n = int(np.ceil(abs(dv) / RAMP_STEP_V))
        dt = abs(dv) / n / RAMP_RATE_V_S
        start = self.u_now
        for k in range(1, n + 1):
            if stop_event is not None and stop_event.is_set():
                return False
            self.set_control_voltage(start + dv * k / n)
            time.sleep(dt)
        return True

    # ── Gaussmeter ───────────────────────────────────────────────────────────
    def read_gaussmeter(self):
        """Hardware-getaktete Messung über GAUSS_PERIODS ganze Netzperioden.
        Rückgabe (Mittelwert, Standardabweichung der Einzelsamples).
        Bei Ressourcenkonflikt (z. B. vacuum_monitor läuft gleichzeitig) wird
        bis zu GAUSS_RETRIES-mal wiederholt."""
        n = GAUSS_SAMPLES
        if SIMULATE:
            time.sleep(n / GAUSS_RATE_HZ)
            t = np.arange(n) / GAUSS_RATE_HZ
            b0 = 0.8 * self.u_now + 0.03 * self.u_now ** 2
            data = (b0 + 0.01 * np.sin(2 * np.pi * LINE_FREQ_HZ * t + _RNG.uniform(0, 6.3))
                    + _RNG.normal(0, 0.001, n))
            return float(data.mean()), float(data.std(ddof=1))
        last_exc = None
        for attempt in range(GAUSS_RETRIES):
            try:
                with nidaqmx.Task() as task:
                    task.ai_channels.add_ai_voltage_chan(
                        f"{self.daq_device}/{self.ai_channel}",
                        terminal_config=TerminalConfiguration.RSE,
                        min_val=-10.0, max_val=10.0)
                    task.timing.cfg_samp_clk_timing(
                        GAUSS_RATE_HZ, sample_mode=AcquisitionType.FINITE,
                        samps_per_chan=n)
                    data = task.read(number_of_samples_per_channel=n,
                                     timeout=n / GAUSS_RATE_HZ + 2.0)
                arr = np.asarray(data, float)
                return float(arr.mean()), float(arr.std(ddof=1))
            except Exception as exc:
                last_exc = exc
                if attempt < GAUSS_RETRIES - 1:
                    time.sleep(GAUSS_RETRY_DELAY_S)
        raise last_exc

    # ── Picoamperemeter ──────────────────────────────────────────────────────
    def configure_picoammeter(self, nplc, zero_correct=False):
        self.nplc = nplc
        if SIMULATE or self.pico is None:
            return
        self.pico.write(f":SENS:CURR:NPLC {nplc}")
        if zero_correct:
            # Zero-Korrektur nach Keithley 6485/6487-Handbuch
            self.pico.write(":SYST:ZCH ON")
            self.pico.write(":SENS:CURR:RANG 2e-9")
            self.pico.write(":INIT")
            self.pico.query("*OPC?")
            self.pico.write(":SYST:ZCOR:ACQ")
            self.pico.write(":SYST:ZCOR ON")
            self.pico.write(":SENS:CURR:RANG:AUTO ON")

    def set_zero_check(self, on):
        if SIMULATE or self.pico is None:
            return
        self.pico.write(f":SYST:ZCH {'ON' if on else 'OFF'}")

    def read_picoampere(self):
        """Ein Messwert in A; Überlauf → NaN."""
        if SIMULATE:
            time.sleep(t_read(self.nplc))
            return sim_spectrum(self.u_now, self.sim_energy)
        response = self.pico.query("READ?").strip()
        # Keithley sendet ggf. mehrere Felder, z. B.
        # "+2.187456E-09A,+8.628449E+04,+5.120000E+02" – das erste ist der Messwert
        first = re.sub(r"[A-Za-z]+$", "", response.split(",")[0].strip())
        value = float(first)
        if abs(value) > PICO_OVERFLOW_A:
            return float("nan")
        return value

    def read_picoampere_n(self, n, stop_event=None):
        """Bis zu n Messungen; bricht bei gesetztem stop_event vorzeitig ab."""
        values = []
        for _ in range(n):
            if stop_event is not None and stop_event.is_set():
                break
            values.append(self.read_picoampere())
        return np.array(values, float)


def emergency_zero(daq_device, ao_channel):
    """Setzt den AO-Ausgang direkt auf 0 V (nur Notfall, ohne Rampe)."""
    if SIMULATE:
        return True
    try:
        with nidaqmx.Task() as task:
            task.ao_channels.add_ao_voltage_chan(
                f"{daq_device}/{ao_channel}", min_val=-10.0, max_val=10.0)
            task.write(0.0)
        return True
    except Exception:
        return False


# ═══════════════════════════════════════════════════════════════════════════════
#  Kleine GUI-Helfer
# ═══════════════════════════════════════════════════════════════════════════════

class Tooltip:
    """Einfacher Tooltip; Text über .text änderbar."""

    def __init__(self, widget, text=""):
        self.widget = widget
        self.text = text
        self.tip = None
        widget.bind("<Enter>", self._show, add="+")
        widget.bind("<Leave>", self._hide, add="+")

    def _show(self, _=None):
        if not self.text or self.tip is not None:
            return
        x = self.widget.winfo_rootx() + 10
        y = self.widget.winfo_rooty() + self.widget.winfo_height() + 4
        self.tip = tw = tk.Toplevel(self.widget)
        tw.wm_overrideredirect(True)
        tw.wm_geometry(f"+{x}+{y}")
        tk.Label(tw, text=self.text, bg="#fffbe6", fg=TEXT, relief="solid",
                 bd=1, font=FONT_SMALL, padx=5, pady=3, wraplength=420,
                 justify="left").pack()

    def _hide(self, _=None):
        if self.tip is not None:
            self.tip.destroy()
            self.tip = None


CSV_COLUMNS = ["Schritt", "U_control_V", "B_mean_V", "B_std_V", "B_drift_V",
               "I_mean_A", "I_std_A", "I_sem_A", "n_meas", "n_overflow", "t_s"]

STATUS_TEXT = {"done": "fertig", "aborted": "abgebrochen", "error": "Fehler"}


def ascii_only(text):
    """CSV-Kopfzeilen ohne Umlaute/Sonderzeichen (Kodierungsärger vermeiden)."""
    repl = {"ä": "ae", "ö": "oe", "ü": "ue", "Ä": "Ae", "Ö": "Oe", "Ü": "Ue",
            "ß": "ss", "–": "-", "→": "->", "≈": "~", "·": "*"}
    for k, v in repl.items():
        text = text.replace(k, v)
    return text.encode("ascii", "replace").decode("ascii")


# ═══════════════════════════════════════════════════════════════════════════════
#  Haupt-GUI
# ═══════════════════════════════════════════════════════════════════════════════

class MassScanApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Massenspektrum-Scan  ·  BNC-2090A"
                   + ("  ·  SIMULATION" if SIMULATE else ""))
        self.configure(bg=BG)
        self.resizable(True, True)
        self.minsize(1100, 720)

        # Zustand
        self._scan_thread = None
        self._running = False
        self._quitting = False
        self._quit_deadline = 0.0
        self._stop_event = threading.Event()
        self._queue = queue.Queue()
        self._pico = None          # offene pyvisa-Verbindung (nach „Connect“)
        self._pico_idn = ""
        self._csv = None
        self._csv_failed = False
        self._last_save_path = None
        self._scan_start_t = None
        self._t_first = None
        self._plan = []            # aktueller Plan aus den Eingaben
        self._active_plan = []     # Plan des laufenden/letzten Scans
        self._active_cum = None    # kumulierte geschätzte Kosten je Punkt
        self._lock_widgets = []    # während des Scans gesperrt

        # Messdaten
        self._voltages, self._currents, self._stdevs, self._sems = [], [], [], []
        self._bfields, self._bstds, self._bdrifts, self._nmeas = [], [], [], []

        # Plot-Zustand
        self._log_scale = False
        self._show_peaks = False
        self._show_mq = False
        self._peak_energy = float(PEAK_ENERGIES[0]) if PEAK_ENERGIES else 1400.0
        self._plot_dirty = False
        self._b_dirty = False
        self._last_draw = 0.0

        # Standard-Scan-Plan aus der Peaktabelle
        peaks, _ = peaks_for_energy(self._peak_energy)
        self._segments = auto_segments(peaks, 0.40, 1.20, 0.002, 0.02, 0.010, 10, 3)

        self._build_styles()
        self._build_layout()
        self._refresh_segment_table()
        self._on_mode_changed(switch_tab=False)
        self.after(100, self._poll_queue)

    # ── Styles ────────────────────────────────────────────────────────────────
    def _build_styles(self):
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure(".", background=BG, foreground=TEXT,
                        fieldbackground=BG3, bordercolor=BORDER,
                        troughcolor=BG2, selectbackground=ACCENT,
                        selectforeground=BG, font=FONT_UI)
        style.configure("TFrame", background=BG)
        style.configure("Card.TFrame", background=BG2, relief="flat")
        style.configure("TLabel", background=BG, foreground=TEXT)
        style.configure("TEntry", fieldbackground=BG3, foreground=TEXT,
                        insertcolor=TEXT, bordercolor=BORDER, padding=3)
        style.configure("TCombobox", fieldbackground=BG3, foreground=TEXT,
                        selectbackground=BG3, selectforeground=TEXT)
        style.configure("TSpinbox", fieldbackground=BG3, foreground=TEXT,
                        insertcolor=TEXT, bordercolor=BORDER)
        style.map("TSpinbox", fieldbackground=[("disabled", BG)],
                  foreground=[("disabled", TEXT_DIM)])
        style.map("TEntry", fieldbackground=[("disabled", BG)],
                  foreground=[("disabled", TEXT_DIM)])
        style.configure("Green.TButton", background=ACCENT2, foreground=BG,
                        font=("Segoe UI", 10, "bold"), bordercolor=ACCENT2,
                        focuscolor=ACCENT2, padding=(12, 6))
        style.map("Green.TButton",
                  background=[("active", "#15803d"), ("disabled", BG3)],
                  foreground=[("disabled", TEXT_DIM)])
        style.configure("Red.TButton", background=WARN, foreground=BG,
                        font=("Segoe UI", 10, "bold"), bordercolor=WARN,
                        padding=(12, 6))
        style.map("Red.TButton",
                  background=[("active", "#b91c1c"), ("disabled", BG3)],
                  foreground=[("disabled", TEXT_DIM)])
        style.configure("Card.TRadiobutton", background=BG2, foreground=TEXT)
        style.map("Card.TRadiobutton", background=[("active", BG2)])
        style.configure("Card.TCheckbutton", background=BG2, foreground=TEXT,
                        font=FONT_SMALL)
        style.map("Card.TCheckbutton", background=[("active", BG2)])
        style.configure("Card.TLabelframe", background=BG2, bordercolor=BORDER)
        style.configure("Card.TLabelframe.Label", background=BG2,
                        foreground=TEXT_DIM, font=FONT_HEAD)
        style.configure("Treeview", background=BG, foreground=TEXT,
                        fieldbackground=BG, rowheight=20, font=FONT_MONO,
                        bordercolor=BORDER)
        style.configure("Treeview.Heading", background=BG3, foreground=TEXT_DIM,
                        font=FONT_HEAD)
        style.map("Treeview", background=[("selected", "#dbeafe")],
                  foreground=[("selected", TEXT)])
        style.configure("Dark.TNotebook", background=BG3, bordercolor=BORDER,
                        tabmargins=[2, 2, 0, 0])
        style.configure("Dark.TNotebook.Tab", background=BG3, foreground=TEXT_DIM,
                        font=("Segoe UI", 9, "bold"), padding=[12, 5])
        style.map("Dark.TNotebook.Tab",
                  background=[("selected", BG2), ("active", BORDER)],
                  foreground=[("selected", ACCENT), ("active", TEXT)])

    # ── Layout ────────────────────────────────────────────────────────────────
    def _build_layout(self):
        main = ttk.Frame(self)
        main.pack(fill="both", expand=True, padx=12, pady=12)
        main.columnconfigure(1, weight=1)
        main.rowconfigure(0, weight=1)

        sidebar = ttk.Frame(main, style="Card.TFrame", width=390)
        sidebar.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
        sidebar.pack_propagate(False)
        self._build_sidebar(sidebar)

        right = ttk.Frame(main)
        right.grid(row=0, column=1, sticky="nsew")
        right.rowconfigure(0, weight=3)
        right.rowconfigure(1, weight=1)
        right.columnconfigure(0, weight=1)
        self._build_plot(right)
        self._build_log(right)

    def _section(self, parent, title):
        tk.Label(parent, text=f"  {title}  ", bg=BG3, fg=TEXT_DIM,
                 font=FONT_HEAD, anchor="w").pack(fill="x", padx=8, pady=(12, 4))

    def _row(self, parent, label, widget_factory):
        f = tk.Frame(parent, bg=BG2)
        f.pack(fill="x", padx=10, pady=2)
        tk.Label(f, text=label, bg=BG2, fg=TEXT_DIM, font=FONT_UI, width=20,
                 anchor="w").pack(side="left")
        w = widget_factory(f)
        w.pack(side="right", fill="x", expand=True)
        return w

    def _small_button(self, parent, text, cmd, fg=ACCENT):
        return tk.Button(parent, text=text, command=cmd, bg=BG3, fg=fg,
                         font=("Segoe UI", 8, "bold"), bd=0, padx=6, pady=2,
                         activebackground=BORDER, activeforeground=TEXT,
                         disabledforeground="#a0aec0", cursor="hand2")

    def _toggle_button(self, parent, text, cmd, active):
        return tk.Button(parent, text=text, font=("Segoe UI", 8, "bold"),
                         bg=ACCENT if active else BG3,
                         fg="#ffffff" if active else TEXT_DIM,
                         relief="flat", padx=8, pady=2, cursor="hand2", bd=0,
                         command=cmd)

    @staticmethod
    def _set_toggle(btn_on, btn_off, color=ACCENT):
        btn_on.config(bg=color, fg="#ffffff")
        btn_off.config(bg=BG3, fg=TEXT_DIM)

    def _build_sidebar(self, parent):
        # ── Titel ──
        tk.Label(parent, text="⚛  MASS SCAN", bg=BG2, fg=ACCENT,
                 font=("Segoe UI", 14, "bold"), anchor="w"
                 ).pack(fill="x", padx=14, pady=(12, 0))
        sub_row = tk.Frame(parent, bg=BG2)
        sub_row.pack(fill="x", padx=14, pady=(0, 6))
        tk.Label(sub_row, text="BNC-2090A  ·  Magnetanalysator", bg=BG2,
                 fg=TEXT_DIM, font=FONT_SMALL).pack(side="left")
        if SIMULATE:
            tk.Label(sub_row, text="⚠  SIMULATION", bg="#fff7ed", fg=ORANGE,
                     font=("Segoe UI", 8, "bold"), padx=6, pady=2
                     ).pack(side="right")
        ttk.Separator(parent, orient="horizontal").pack(fill="x", padx=8)

        # ── Schnittstellen ──
        self._section(parent, "SCHNITTSTELLEN")
        self.var_daq = tk.StringVar(value="")
        self.var_ao_ch = tk.StringVar(value="ao0")
        self.var_ai_ch = tk.StringVar(value="ai0")
        self.var_gpib = tk.StringVar(value="")

        def make_device_row(kind):
            def factory(p):
                btn = tk.Button(p, text="Connect", bg=BG3, fg=TEXT_DIM,
                                font=("Segoe UI", 8, "bold"), bd=0, padx=6,
                                pady=1, activebackground=BORDER,
                                activeforeground=TEXT, cursor="hand2", width=8,
                                disabledforeground="#a0aec0",
                                command=self._connect_daq if kind == "daq"
                                else self._connect_gpib)
                btn.pack(side="right")
                lbl = tk.Label(p, text="●", bg=BG2, fg=TEXT_DIM,
                               font=("Segoe UI", 10))
                lbl.pack(side="right", padx=(0, 2))
                scan_btn = tk.Button(p, text="⟳", bg=BG3, fg=ACCENT,
                                     font=("Segoe UI", 10, "bold"), bd=0, padx=4,
                                     activebackground=BORDER,
                                     activeforeground=ACCENT, cursor="hand2",
                                     disabledforeground="#a0aec0",
                                     command=self._scan_daq if kind == "daq"
                                     else self._scan_gpib)
                scan_btn.pack(side="right", padx=(0, 2))
                cb = ttk.Combobox(p, textvariable=self.var_daq if kind == "daq"
                                  else self.var_gpib, values=[], width=12)
                cb.pack(side="right", padx=(0, 2))
                tip = Tooltip(lbl, "nicht verbunden")
                self._lock_widgets += [btn, scan_btn, cb]
                if kind == "daq":
                    self._btn_conn_daq, self._lbl_status_daq = btn, lbl
                    self._daq_cb, self._tip_daq = cb, tip
                else:
                    self._btn_conn_gpib, self._lbl_status_gpib = btn, lbl
                    self._gpib_cb, self._tip_gpib = cb, tip
                return cb
            return factory

        self._row(parent, "DAQ-Gerät", make_device_row("daq"))
        self._cb_ao = self._row(parent, "Magnet AO-Kanal", lambda p: ttk.Combobox(
            p, textvariable=self.var_ao_ch, values=["ao0", "ao1"], width=14,
            state="readonly"))
        self._cb_ai = self._row(parent, "Gaussmeter AI-Kanal", lambda p: ttk.Combobox(
            p, textvariable=self.var_ai_ch, values=[f"ai{i}" for i in range(8)],
            width=14, state="readonly"))
        self._lock_widgets += [self._cb_ao, self._cb_ai]
        self._row(parent, "Picoamperemeter GPIB", make_device_row("gpib"))
        self.after(200, self._scan_daq)
        self.after(200, self._scan_gpib)

        ttk.Separator(parent, orient="horizontal").pack(fill="x", padx=8, pady=4)

        # ── Scan-Parameter ──
        self._section(parent, "SCAN-PARAMETER")
        f = tk.Frame(parent, bg=BG2)
        f.pack(fill="x", padx=10, pady=2)
        tk.Label(f, text="Scan-Modus", bg=BG2, fg=TEXT_DIM, font=FONT_UI,
                 width=20, anchor="w").pack(side="left")
        self.var_mode = tk.StringVar(value="segments")
        rb_seg = ttk.Radiobutton(f, text="Segmente", value="segments",
                                 variable=self.var_mode, style="Card.TRadiobutton",
                                 command=self._on_mode_changed)
        rb_uni = ttk.Radiobutton(f, text="Gleichmäßig", value="uniform",
                                 variable=self.var_mode, style="Card.TRadiobutton",
                                 command=self._on_mode_changed)
        rb_seg.pack(side="right")
        rb_uni.pack(side="right", padx=(0, 6))
        self._lock_widgets += [rb_seg, rb_uni]

        self.var_v_start = tk.StringVar(value="0.400")
        self.var_v_step = tk.StringVar(value="0.0050")
        self.var_n_steps = tk.StringVar(value="161")
        self.var_n_meas = tk.StringVar(value="10")
        self.var_settle = tk.StringVar(value="0.20")

        def spin(var, frm, to, inc, fmt):
            def factory(p):
                sb = ttk.Spinbox(p, textvariable=var, from_=frm, to=to,
                                 increment=inc, width=14, format=fmt,
                                 command=self._refresh_plan)
                sb.bind("<KeyRelease>", self._refresh_plan)
                sb.bind("<FocusOut>", self._refresh_plan)
                return sb
            return factory

        self._sb_v_start = self._row(parent, "Startspannung (V)",
                                     spin(self.var_v_start, V_MIN, V_MAX, 0.01, "%.3f"))
        self._sb_v_step = self._row(parent, "Spannungsinkrement (V)",
                                    spin(self.var_v_step, MIN_STEP_V, 5, 0.0005, "%.4f"))
        self._sb_n_steps = self._row(parent, "Anzahl Schritte",
                                     spin(self.var_n_steps, 1, MAX_POINTS, 1, "%.0f"))

        f_end = tk.Frame(parent, bg=BG2)
        f_end.pack(fill="x", padx=10, pady=2)
        self.lbl_v_end_caption = tk.Label(f_end, text="Endspannung (V)", bg=BG2,
                                          fg=TEXT_DIM, font=FONT_UI, width=20,
                                          anchor="w")
        self.lbl_v_end_caption.pack(side="left")
        self.lbl_v_end = tk.Label(f_end, text="—", bg=BG3, fg=ACCENT2,
                                  font=("Courier New", 11, "bold"), width=14,
                                  anchor="e", padx=6)
        self.lbl_v_end.pack(side="right")

        self._sb_n_meas = self._row(parent, "Messungen/Punkt",
                                    spin(self.var_n_meas, 1, 1000, 1, "%.0f"))

        def make_speed(p):
            cb = ttk.Combobox(p, values=list(SPEED_OPTIONS), state="readonly",
                              width=14)
            cb.set("Slow   (10 NPLC)")
            cb.bind("<<ComboboxSelected>>", self._refresh_plan)
            return cb
        self._cb_speed = self._row(parent, "Auslesegeschwindigkeit", make_speed)
        self._sb_settle = self._row(parent, "Einschwingzeit (s)",
                                    spin(self.var_settle, 0.0, 60.0, 0.05, "%.2f"))
        self._lock_widgets += [self._cb_speed, self._sb_settle]

        ttk.Separator(parent, orient="horizontal").pack(fill="x", padx=8, pady=6)

        # ── Fortschritt ──
        self._progress_pct = 0.0
        pb_frame = tk.Frame(parent, bg=BORDER, bd=0)
        pb_frame.pack(fill="x", padx=10, pady=(2, 2))
        self._pb_canvas = tk.Canvas(pb_frame, height=18, bd=0,
                                    highlightthickness=0, bg="#d1d5db")
        self._pb_canvas.pack(fill="x")
        self._pb_bar = self._pb_canvas.create_rectangle(0, 0, 0, 18, fill=ACCENT,
                                                        outline="")
        self._pb_text = self._pb_canvas.create_text(
            6, 9, text="0 %", fill=ACCENT, font=("Segoe UI", 8, "bold"), anchor="w")
        self._pb_canvas.bind("<Configure>", self._redraw_progress)
        self.lbl_progress = tk.Label(parent, text="Bereit", bg=BG2, fg=TEXT_DIM,
                                     font=FONT_SMALL, anchor="w", justify="left",
                                     wraplength=360)
        self.lbl_progress.pack(fill="x", padx=12, pady=(0, 1))
        self.lbl_duration = tk.Label(parent, text="", bg=BG2, fg=TEXT_DIM,
                                     font=FONT_SMALL, anchor="w", justify="left",
                                     wraplength=360)
        self.lbl_duration.pack(fill="x", padx=12, pady=(0, 1))
        self.lbl_elapsed = tk.Label(parent, text="", bg=BG2, fg=TEXT_DIM,
                                    font=FONT_SMALL, anchor="w")
        self.lbl_elapsed.pack(fill="x", padx=12, pady=(0, 2))

        ttk.Separator(parent, orient="horizontal").pack(fill="x", padx=8, pady=6)

        # ── Buttons ──
        btn_frame = tk.Frame(parent, bg=BG2)
        btn_frame.pack(fill="x", padx=10, pady=(0, 8))
        self.btn_start = ttk.Button(btn_frame, text="▶  Scan starten",
                                    style="Green.TButton", command=self._start_scan)
        self.btn_start.pack(fill="x", pady=2)
        self.btn_stop = ttk.Button(btn_frame, text="■  Abbrechen",
                                   style="Red.TButton", command=self._stop_scan)
        self.btn_stop.pack(fill="x", pady=2)
        self.btn_stop.state(["disabled"])
        row = tk.Frame(btn_frame, bg=BG2)
        row.pack(fill="x", pady=(2, 2))
        self.btn_reset = ttk.Button(row, text="🗑  Zurücksetzen", command=self._reset)
        self.btn_reset.pack(side="left", fill="x", expand=True, padx=(0, 2))
        ttk.Button(row, text="⏻  Beenden", style="Red.TButton",
                   command=self._quit).pack(side="left", fill="x", expand=True,
                                            padx=(2, 0))
        self._lock_widgets.append(self.btn_reset)

        # Speicherordner
        tk.Label(btn_frame, text="💾  Speicherordner:", bg=BG2, fg=TEXT_DIM,
                 font=FONT_HEAD, anchor="w").pack(fill="x", pady=(6, 1))
        dir_row = tk.Frame(btn_frame, bg=BG2)
        dir_row.pack(fill="x", pady=(0, 2))
        self.var_save_dir = tk.StringVar(value=str(Path.home() / "Documents"))
        dir_entry = tk.Entry(dir_row, textvariable=self.var_save_dir, bg="#ffffff",
                             fg=TEXT, insertbackground=TEXT, relief="solid",
                             font=("Courier New", 8), bd=1,
                             disabledbackground=BG, disabledforeground=TEXT_DIM)
        dir_entry.pack(side="left", fill="x", expand=True, ipady=4, padx=(0, 3))
        browse = tk.Button(dir_row, text="📂", bg=BG3, fg=ACCENT,
                           font=("Segoe UI", 10), bd=0, padx=4,
                           activebackground=BORDER, activeforeground=ACCENT,
                           cursor="hand2", command=self._browse_save_dir)
        browse.pack(side="right")
        self._lock_widgets += [dir_entry, browse]
        self.lbl_filename = tk.Label(btn_frame, text="–  noch kein Scan", bg="#ffffff",
                                     fg=TEXT_DIM, font=("Courier New", 8),
                                     anchor="w", padx=6, pady=4, wraplength=340,
                                     justify="left", relief="solid", bd=1,
                                     cursor="hand2")
        self.lbl_filename.pack(fill="x", pady=(0, 2))
        self.lbl_filename.bind("<Button-1>", self._open_save_dir)
        self._tip_filename = Tooltip(self.lbl_filename,
                                     "Klick öffnet den Speicherordner")

    # ── Fortschrittsbalken ───────────────────────────────────────────────────
    def _set_progress(self, pct):
        self._progress_pct = max(0.0, min(100.0, pct))
        self._redraw_progress()

    def _redraw_progress(self, _=None):
        w = self._pb_canvas.winfo_width()
        if w < 2:
            return
        filled = int(w * self._progress_pct / 100)
        self._pb_canvas.coords(self._pb_bar, 0, 0, filled, 18)
        self._pb_canvas.itemconfig(self._pb_text, text=f"{self._progress_pct:.0f} %",
                                   fill="#ffffff" if filled > 40 else ACCENT)

    # ── Plots ────────────────────────────────────────────────────────────────
    def _build_plot(self, parent):
        outer = tk.Frame(parent, bg=BG2, bd=0, highlightthickness=1,
                         highlightbackground=BORDER)
        outer.grid(row=0, column=0, sticky="nsew", pady=(0, 6))
        self._notebook = ttk.Notebook(outer, style="Dark.TNotebook")
        self._notebook.pack(fill="both", expand=True)
        self._notebook.bind("<<NotebookTabChanged>>",
                            lambda e: self._flush_draw(force=True))

        # --- Tab 1: Massenspektrum ---
        tab1 = tk.Frame(self._notebook, bg=BG2)
        self._notebook.add(tab1, text="  Massenspektrum  ")
        self.fig = Figure(figsize=(8, 4.5), dpi=100, facecolor=BG2)
        self.ax = self.fig.add_subplot(111)
        self._style_axes(self.ax, "Control Voltage (V)", "Strom (A)",
                         "Massenspektrum – Live")
        self._ln_i, = self.ax.plot([], [], color=ACCENT, linewidth=1.4, marker="o",
                                   markersize=3, markerfacecolor=ACCENT2,
                                   markeredgecolor=ACCENT, zorder=3)
        self._err_i = LineCollection([], colors=ACCENT2, linewidths=0.8, zorder=3)
        self.ax.add_collection(self._err_i, autolim=False)
        self._band_i = None
        self._rug = None
        self._peak_artists = []
        self._secax = None

        bar = tk.Frame(tab1, bg=BG2)
        bar.pack(fill="x", side="bottom", pady=(2, 4))
        tk.Label(bar, text="Y-Achse:", bg=BG2, fg=TEXT_DIM,
                 font=FONT_SMALL).pack(side="left", padx=(8, 4))
        self.btn_lin = self._toggle_button(bar, "Linear",
                                           lambda: self._set_yscale(False), True)
        self.btn_lin.pack(side="left", padx=2)
        self.btn_log = self._toggle_button(bar, "Log",
                                           lambda: self._set_yscale(True), False)
        self.btn_log.pack(side="left", padx=2)
        tk.Frame(bar, bg=BORDER, width=1).pack(side="left", fill="y", padx=8, pady=2)

        tk.Label(bar, text="Peakmarker  Energie (eV):", bg=BG2, fg=TEXT_DIM,
                 font=FONT_SMALL).pack(side="left")
        self.var_energy = tk.StringVar(value=f"{self._peak_energy:g}")
        cb_e = ttk.Combobox(bar, textvariable=self.var_energy,
                            values=[str(e) for e in PEAK_ENERGIES], width=6,
                            font=FONT_SMALL)
        cb_e.pack(side="left", padx=(2, 6))
        self._bind_energy_widget(cb_e)
        self.btn_peaks_off = self._toggle_button(bar, "Aus",
                                                 lambda: self._set_peaks(False), True)
        self.btn_peaks_off.pack(side="left", padx=2)
        self.btn_peaks_on = self._toggle_button(bar, "Anzeigen",
                                                lambda: self._set_peaks(True), False)
        self.btn_peaks_on.pack(side="left", padx=2)
        tk.Frame(bar, bg=BORDER, width=1).pack(side="left", fill="y", padx=8, pady=2)
        tk.Label(bar, text="m/q-Achse:", bg=BG2, fg=TEXT_DIM,
                 font=FONT_SMALL).pack(side="left")
        self.btn_mq_off = self._toggle_button(bar, "Aus",
                                              lambda: self._set_mq_axis(False), True)
        self.btn_mq_off.pack(side="left", padx=2)
        self.btn_mq_on = self._toggle_button(bar, "Anzeigen",
                                             lambda: self._set_mq_axis(True), False)
        self.btn_mq_on.pack(side="left", padx=2)
        Tooltip(self.btn_mq_on,
                "Obere Achse m/q aus U = k·√(m/q·E), k gefittet an die Peaktabelle.\n"
                "Nur Orientierung: Hysterese und Sättigung des Magneten sind "
                "nicht berücksichtigt.")

        self.canvas = FigureCanvasTkAgg(self.fig, master=tab1)
        self.canvas.get_tk_widget().pack(fill="both", expand=True)

        # --- Tab 2: Magnetfeld ---
        tab2 = tk.Frame(self._notebook, bg=BG2)
        self._notebook.add(tab2, text="  Magnetfeld  ")
        self.fig_b = Figure(figsize=(8, 4.5), dpi=100, facecolor=BG2)
        self.ax_b = self.fig_b.add_subplot(111)
        self._style_axes(self.ax_b, "Control Voltage (V)", "B-Feld (V)",
                         "Magnetfeldverlauf – Live")
        self._ln_b, = self.ax_b.plot([], [], color="#e11d48", linewidth=1.4,
                                     marker="o", markersize=3,
                                     markerfacecolor="#fb7185", zorder=3)
        self._err_b = LineCollection([], colors="#fb7185", linewidths=0.8, zorder=3)
        self.ax_b.add_collection(self._err_b, autolim=False)
        self._band_b = None
        self.canvas_b = FigureCanvasTkAgg(self.fig_b, master=tab2)
        self.canvas_b.get_tk_widget().pack(fill="both", expand=True)

        # --- Tab 3: Scan-Plan ---
        tab3 = tk.Frame(self._notebook, bg=BG2)
        self._notebook.add(tab3, text="  Scan-Plan  ")
        self._build_plan_tab(tab3)

        self.canvas.draw()
        self.canvas_b.draw()

    def _style_axes(self, ax, xlabel, ylabel, title, small=False):
        fs = 8 if small else 9
        ax.set_facecolor(BG)
        ax.tick_params(colors=TEXT_DIM, labelsize=7 if small else 8)
        ax.spines[:].set_color(BORDER)
        ax.xaxis.label.set_color(TEXT_DIM)
        ax.yaxis.label.set_color(TEXT_DIM)
        ax.set_xlabel(xlabel, fontsize=fs)
        ax.set_ylabel(ylabel, fontsize=fs)
        ax.set_title(title, color=TEXT, fontsize=fs + 1, pad=6 if small else 8)
        ax.grid(True, color=BG3, linewidth=0.7, linestyle="--")

    # ── Tab „Scan-Plan“ ──────────────────────────────────────────────────────
    def _build_plan_tab(self, tab):
        tab.columnconfigure(0, weight=1)
        tab.rowconfigure(2, weight=1)

        top = tk.Frame(tab, bg=BG2)
        top.grid(row=0, column=0, sticky="nsew", padx=8, pady=(8, 2))
        top.columnconfigure(0, weight=1)

        # Segmenttabelle
        left = tk.Frame(top, bg=BG2)
        left.grid(row=0, column=0, sticky="nsew", padx=(0, 10))
        tk.Label(left, text="SEGMENTE  (es wird immer aufsteigend gemessen)",
                 bg=BG2, fg=TEXT_DIM, font=FONT_HEAD, anchor="w").pack(fill="x")
        tf = tk.Frame(left, bg=BG2)
        tf.pack(fill="both", expand=True, pady=(2, 4))
        cols = ("Nr", "Start (V)", "Ende (V)", "Schritt (V)", "Mess./Pkt", "Punkte")
        self._seg_tree = ttk.Treeview(tf, columns=cols, show="headings", height=8,
                                      selectmode="browse")
        for c, w in zip(cols, (34, 78, 78, 80, 70, 58)):
            self._seg_tree.heading(c, text=c)
            self._seg_tree.column(c, width=w, anchor="center", stretch=True)
        sb = ttk.Scrollbar(tf, orient="vertical", command=self._seg_tree.yview)
        self._seg_tree.configure(yscrollcommand=sb.set)
        self._seg_tree.pack(side="left", fill="both", expand=True)
        sb.pack(side="right", fill="y")
        self._seg_tree.bind("<<TreeviewSelect>>", self._on_segment_selected)

        ed = tk.Frame(left, bg=BG2)
        ed.pack(fill="x")
        self._seg_entries = {}
        for col, (key, lbl, default) in enumerate((
                ("start", "Start (V)", "0.400"), ("end", "Ende (V)", "0.500"),
                ("step", "Schritt (V)", "0.002"), ("n", "Mess./Pkt", "10"))):
            ed.columnconfigure(col, weight=1)
            tk.Label(ed, text=lbl, bg=BG2, fg=TEXT_DIM, font=FONT_SMALL
                     ).grid(row=0, column=col, sticky="w", padx=(0, 4))
            e = ttk.Entry(ed, width=9)
            e.insert(0, default)
            e.grid(row=1, column=col, sticky="ew", padx=(0, 4))
            self._seg_entries[key] = e
            self._lock_widgets.append(e)

        btns = tk.Frame(left, bg=BG2)
        btns.pack(fill="x", pady=(4, 0))
        for text, cmd, lock in (("＋ Hinzufügen", self._seg_add, True),
                                ("✎ Ändern", self._seg_update, True),
                                ("－ Entfernen", self._seg_delete, True),
                                ("Alle löschen", self._seg_clear, True),
                                ("Laden …", self._plan_load, True),
                                ("Speichern …", self._plan_save, False)):
            b = self._small_button(btns, text, cmd)
            b.pack(side="left", padx=(0, 4))
            if lock:
                self._lock_widgets.append(b)

        # Rechte Spalte: Automatik + Optionen
        right = tk.Frame(top, bg=BG2)
        right.grid(row=0, column=1, sticky="ne")

        auto = ttk.LabelFrame(right, text=" Automatisch aus Peakliste ",
                              style="Card.TLabelframe", padding=(8, 4))
        auto.pack(fill="x")
        self.var_auto_lo = tk.StringVar(value="0.40")
        self.var_auto_hi = tk.StringVar(value="1.20")
        self.var_auto_fine = tk.StringVar(value="0.002")
        self.var_auto_coarse = tk.StringVar(value="0.02")
        self.var_auto_margin = tk.StringVar(value="0.010")
        self.var_auto_nfine = tk.StringVar(value="10")
        self.var_auto_ncoarse = tk.StringVar(value="3")

        def grid_row(parent, r, label, widget, tip=None):
            lbl = tk.Label(parent, text=label, bg=BG2, fg=TEXT_DIM, font=FONT_SMALL,
                           anchor="w")
            lbl.grid(row=r, column=0, sticky="w", pady=1)
            widget.grid(row=r, column=1, sticky="ew", padx=(6, 0), pady=1)
            if tip:
                Tooltip(lbl, tip)

        cb_e2 = ttk.Combobox(auto, textvariable=self.var_energy,
                             values=[str(e) for e in PEAK_ENERGIES], width=8)
        self._bind_energy_widget(cb_e2)
        grid_row(auto, 0, "Energie (eV)", cb_e2,
                 "Gleiche Energie wie die Peakmarker. Nicht tabellierte Energien "
                 "werden ∝ √E aus der nächsten Tabellenenergie skaliert.")
        for r, (label, var, tip) in enumerate((
                ("Bereich von (V)", self.var_auto_lo, None),
                ("Bereich bis (V)", self.var_auto_hi, None),
                ("Feinschritt (V)", self.var_auto_fine, "Schrittweite in der Nähe der Peaks"),
                ("Grobschritt (V)", self.var_auto_coarse, "Schrittweite zwischen den Peaks"),
                ("Rand um Peak (V)", self.var_auto_margin,
                 "So weit wird links und rechts des erwarteten Peakbandes noch "
                 "fein gemessen (Sicherheit gegen Drift/Kalibrierfehler)."),
                ("Mess./Pkt fein", self.var_auto_nfine, None),
                ("Mess./Pkt grob", self.var_auto_ncoarse,
                 "Weniger Strommessungen zwischen den Peaks sparen zusätzlich Zeit.")),
                start=1):
            e = ttk.Entry(auto, textvariable=var, width=9)
            grid_row(auto, r, label, e, tip)
            self._lock_widgets.append(e)
        b_gen = ttk.Button(auto, text="⚙  Plan erzeugen",
                           command=self._generate_plan_from_peaks)
        b_gen.grid(row=8, column=0, columnspan=2, sticky="ew", pady=(4, 2))
        self._lock_widgets.append(b_gen)

        opt = ttk.LabelFrame(right, text=" Magnet & Picoamperemeter ",
                             style="Card.TLabelframe", padding=(8, 4))
        opt.pack(fill="x", pady=(6, 0))
        self.var_settle_first = tk.StringVar(value="2.0")
        self.var_precond = tk.BooleanVar(value=False)
        self.var_precond_v = tk.StringVar(value=f"{V_MAX:g}")
        self.var_zero_corr = tk.BooleanVar(value=False)
        e_sf = ttk.Entry(opt, textvariable=self.var_settle_first, width=9)
        e_sf.bind("<KeyRelease>", self._refresh_plan)
        grid_row(opt, 0, "Einschwingzeit 1. Punkt (s)", e_sf,
                 "Zusätzliche Wartezeit nach dem Hochfahren auf die Startspannung.")
        cb_pre = ttk.Checkbutton(opt, text="Vorkonditionieren bis (V)",
                                 variable=self.var_precond, style="Card.TCheckbutton",
                                 command=self._refresh_plan)
        e_pre = ttk.Entry(opt, textvariable=self.var_precond_v, width=9)
        e_pre.bind("<KeyRelease>", self._refresh_plan)
        cb_pre.grid(row=1, column=0, sticky="w", pady=1)
        e_pre.grid(row=1, column=1, sticky="ew", padx=(6, 0), pady=1)
        Tooltip(cb_pre, "Vor dem Scan: 0 → U → 0 V. Definiert den Hysterese-Zustand "
                        "des Magneten, damit Scans reproduzierbar sind.")
        cb_zc = ttk.Checkbutton(opt, text="Zero-Korrektur vor Scan",
                                variable=self.var_zero_corr,
                                style="Card.TCheckbutton")
        cb_zc.grid(row=2, column=0, columnspan=2, sticky="w", pady=1)
        Tooltip(cb_zc, "Keithley 6485/6487: SYST:ZCOR:ACQ bei geschlossenem "
                       "Zero-Check (Offset-Abgleich).")
        tk.Label(opt, text=f"Grenzen {V_MIN:g} … {V_MAX:g} V · "
                           f"Rampe {RAMP_RATE_V_S:g} V/s",
                 bg=BG2, fg=TEXT_DIM, font=FONT_SMALL
                 ).grid(row=3, column=0, columnspan=2, sticky="w", pady=(2, 0))
        self._lock_widgets += [e_sf, cb_pre, e_pre, cb_zc]

        # Zusammenfassung
        self.lbl_plan_summary = tk.Label(tab, text="", bg=BG2, fg=TEXT, font=FONT_SMALL,
                                         anchor="w", justify="left")
        self.lbl_plan_summary.grid(row=1, column=0, sticky="ew", padx=10, pady=(2, 2))

        # Vorschau
        self.fig_p = Figure(figsize=(7, 2.0), dpi=100, facecolor=BG2)
        self.ax_p = self.fig_p.add_subplot(111)
        self.canvas_p = FigureCanvasTkAgg(self.fig_p, master=tab)
        self.canvas_p.get_tk_widget().grid(row=2, column=0, sticky="nsew",
                                           padx=4, pady=(0, 4))

    def _bind_energy_widget(self, cb):
        cb.bind("<<ComboboxSelected>>", self._on_peak_energy_changed)
        cb.bind("<Return>", self._on_peak_energy_changed)
        cb.bind("<FocusOut>", self._on_peak_energy_changed)

    # ── Messprotokoll-Tabelle ────────────────────────────────────────────────
    def _build_log(self, parent):
        log_frame = tk.Frame(parent, bg=BG2, bd=0, highlightthickness=1,
                             highlightbackground=BORDER)
        log_frame.grid(row=1, column=0, sticky="nsew")
        header = tk.Frame(log_frame, bg=BG3)
        header.pack(fill="x")
        tk.Label(header, text="  MESSPROTOKOLL", bg=BG3, fg=TEXT_DIM,
                 font=FONT_HEAD, anchor="w").pack(side="left", pady=3)
        cols = ("Nr", "U (V)", "B (V)", "B_std (V)", "ΔB (V)", "I_mean (A)",
                "I_std (A)", "n")
        self.tree = ttk.Treeview(log_frame, columns=cols, show="headings",
                                 height=6, selectmode="none")
        for col, w in zip(cols, (50, 90, 90, 85, 85, 115, 105, 40)):
            self.tree.heading(col, text=col)
            self.tree.column(col, width=w, anchor="center")
        self.tree.tag_configure("odd", background=BG)
        self.tree.tag_configure("even", background=BG2)
        self.tree.tag_configure("ovl", foreground=ORANGE)
        scrollbar = ttk.Scrollbar(log_frame, orient="vertical",
                                  command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

    # ═════════════════════════════════════════════════════════════════════════
    #  Geräte scannen & verbinden
    # ═════════════════════════════════════════════════════════════════════════
    def _scan_daq(self):
        def worker():
            if SIMULATE:
                devices = ["Dev1 (simuliert)", "Dev2 (simuliert)"]
            else:
                try:
                    system = nidaqmx.system.System.local()
                    devices = [f"{d.name}  ({d.product_type})" for d in system.devices]
                except Exception:
                    devices = []
            self._queue.put(("daq_list", devices))
        threading.Thread(target=worker, daemon=True).start()

    def _scan_gpib(self):
        def worker():
            if SIMULATE:
                resources = ["GPIB::22::INSTR (simuliert)",
                             "GPIB::24::INSTR (simuliert)"]
            else:
                try:
                    rm = pyvisa.ResourceManager()
                    resources = [r for r in rm.list_resources() if "GPIB" in r.upper()]
                except Exception:
                    resources = []
            self._queue.put(("gpib_list", resources))
        threading.Thread(target=worker, daemon=True).start()

    def _selected_daq(self):
        parts = self.var_daq.get().split()
        return parts[0] if parts else ""

    def _selected_gpib(self):
        parts = self.var_gpib.get().split()
        return parts[0] if parts else ""

    def _connect_daq(self):
        dev = self._selected_daq()          # im GUI-Thread lesen
        if not dev:
            messagebox.showwarning("DAQ", "Kein DAQ-Gerät ausgewählt.")
            return

        def worker():
            if SIMULATE:
                time.sleep(0.4)
                self._queue.put(("conn_status", "daq", True, f"Verbunden: {dev} (Sim)"))
                return
            try:
                names = [d.name for d in nidaqmx.system.System.local().devices]
                if dev in names:
                    self._queue.put(("conn_status", "daq", True, f"Verbunden: {dev}"))
                else:
                    self._queue.put(("conn_status", "daq", False,
                                     f"Gerät '{dev}' nicht gefunden"))
            except Exception as e:
                self._queue.put(("conn_status", "daq", False, str(e)))
        self._set_conn_status("daq", None, "Verbinde …")
        threading.Thread(target=worker, daemon=True).start()

    def _connect_gpib(self):
        """Verbindet das Picoamperemeter und hält die Verbindung offen."""
        resource = self._selected_gpib()    # im GUI-Thread lesen
        if not resource and not SIMULATE:
            messagebox.showwarning("GPIB", "Keine GPIB-Adresse ausgewählt.")
            return
        old, self._pico, self._pico_idn = self._pico, None, ""

        def worker():
            if SIMULATE:
                time.sleep(0.4)
                self._queue.put(("gpib_connected", None, "SIMULATION"))
                return
            try:
                if old is not None:
                    try:
                        old.close()
                    except Exception:
                        pass
                rm = pyvisa.ResourceManager()
                inst = rm.open_resource(resource)
                inst.timeout = 5000
                inst.write("*RST")
                time.sleep(0.5)
                idn = inst.query("*IDN?").strip()
                self._queue.put(("gpib_connected", inst, idn))
            except Exception as e:
                self._queue.put(("conn_status", "gpib", False, str(e)[:160]))
        self._set_conn_status("gpib", None, "Verbinde …")
        threading.Thread(target=worker, daemon=True).start()

    def _set_conn_status(self, device, ok, text=""):
        if device == "daq":
            lbl, btn, tip = self._lbl_status_daq, self._btn_conn_daq, self._tip_daq
        else:
            lbl, btn, tip = self._lbl_status_gpib, self._btn_conn_gpib, self._tip_gpib
        if ok is None:
            lbl.config(fg="#d97706")
            btn.config(text="…", fg=TEXT_DIM)
        elif ok:
            lbl.config(fg=ACCENT2)
            btn.config(text="OK", fg=ACCENT2)
        else:
            lbl.config(fg=WARN)
            btn.config(text="Fehler", fg=WARN)
        tip.text = text

    # ═════════════════════════════════════════════════════════════════════════
    #  Scan-Plan
    # ═════════════════════════════════════════════════════════════════════════
    def _read_timing(self):
        nplc = SPEED_OPTIONS.get(self._cb_speed.get())
        if nplc is None:
            raise ValueError("Auslesegeschwindigkeit wählen")
        settle = parse_float(self._sb_settle.get(), "Einschwingzeit", 0, 60)
        settle_first = parse_float(self.var_settle_first.get(),
                                   "Einschwingzeit 1. Punkt", 0, 600)
        precond_v = None
        if self.var_precond.get():
            precond_v = parse_float(self.var_precond_v.get(),
                                    "Vorkonditionierungs-Spannung", V_MIN, V_MAX)
        return nplc, settle, settle_first, precond_v

    def _compute_plan(self):
        nplc, settle, settle_first, precond_v = self._read_timing()
        if self.var_mode.get() == "uniform":
            v0 = parse_float(self._sb_v_start.get(), "Startspannung", V_MIN, V_MAX)
            st = parse_float(self._sb_v_step.get(), "Spannungsinkrement", MIN_STEP_V)
            n = parse_int(self._sb_n_steps.get(), "Anzahl Schritte", 1, MAX_POINTS)
            nm = parse_int(self._sb_n_meas.get(), "Messungen/Punkt", 1, 1000)
            segs = [Segment(v0, round(v0 + st * (n - 1), 6), st, nm)]
        else:
            segs = list(self._segments)
            if not segs:
                raise ValueError("Keine Segmente – im Tab „Scan-Plan“ anlegen")
        for k, s in enumerate(segs):
            validate_segment(s, k + 1 if len(segs) > 1 else None)
        plan = build_plan(segs)
        if precond_v is not None and precond_v < plan[-1][0]:
            raise ValueError("Vorkonditionierungs-Spannung muss ≥ Endspannung sein")
        return dict(plan=plan, segments=segs, nplc=nplc, settle=settle,
                    settle_first=settle_first, precond_v=precond_v,
                    duration=estimate_duration(plan, nplc, settle, settle_first,
                                               precond_v))

    def _refresh_plan(self, *_):
        try:
            cfg = self._compute_plan()
        except ValueError as e:
            self._plan = []
            self.lbl_v_end.config(text="—")
            self.lbl_duration.config(text=f"⚠ {e}", fg=WARN)
            self.lbl_plan_summary.config(text=f"⚠ {e}", fg=WARN)
            self._draw_plan_rug()
            self._update_plan_preview()
            return
        plan = cfg["plan"]
        self._plan = plan
        lo, hi = plan[0][0], plan[-1][0]
        seg_mode = self.var_mode.get() == "segments"
        self.lbl_v_end.config(text=f"{lo:.3f}–{hi:.3f}" if seg_mode else f"{hi:.3f}")
        self.lbl_duration.config(
            text=f"⌛ Gesch. Dauer: {fmt_duration(cfg['duration'])}  "
                 f"({len(plan)} Punkte)", fg=TEXT_DIM)

        segs = cfg["segments"]
        txt = (f"{len(segs)} Segment(e) · {len(plan)} Messpunkte · "
               f"{lo:.3f} – {hi:.3f} V · geschätzte Dauer "
               f"{fmt_duration(cfg['duration'])}")
        if len(segs) > 1 and hi > lo:
            finest = min(s.step for s in segs)
            nmax = max(n for _, n in plan)
            n_uni = int(np.floor((hi - lo) / finest + 1e-9)) + 1
            t_uni = (n_uni * point_cost(nmax, cfg["nplc"], cfg["settle"])
                     - cfg["settle"]
                     + scan_overhead(plan, cfg["settle_first"], cfg["precond_v"]))
            saving = 1 - cfg["duration"] / t_uni if t_uni > 0 else 0
            txt += (f"\nVergleich gleichmäßig mit {finest:g} V und {nmax} Mess./Pkt: "
                    f"{n_uni} Punkte, ≈ {fmt_duration(t_uni)}   →   "
                    f"Zeitersparnis ≈ {saving * 100:.0f} %")
        if not seg_mode:
            txt += "\n(Sidebar steht auf „Gleichmäßig“ – die Segmente unten werden "
            txt += "erst im Modus „Segmente“ verwendet.)"
        self.lbl_plan_summary.config(text=txt, fg=TEXT)
        self._draw_plan_rug()
        self._update_plan_preview()

    def _on_mode_changed(self, switch_tab=True):
        seg = self.var_mode.get() == "segments"
        for sb in (self._sb_v_start, self._sb_v_step, self._sb_n_steps,
                   self._sb_n_meas):
            sb.state(["disabled"] if (seg or self._running) else ["!disabled"])
        self.lbl_v_end_caption.config(text="Bereich (V)" if seg else "Endspannung (V)")
        if seg and switch_tab:
            self._notebook.select(2)
        self._refresh_plan()

    # Segment-Tabelle ---------------------------------------------------------
    def _refresh_segment_table(self):
        self._seg_tree.delete(*self._seg_tree.get_children())
        for i, s in enumerate(self._segments):
            try:
                validate_segment(s)
                npts = len(segment_points(s))
            except ValueError:
                npts = "?"
            self._seg_tree.insert("", "end", iid=str(i), values=(
                i + 1, f"{s.start:.4f}", f"{s.end:.4f}", f"{s.step:g}",
                s.n_meas, npts))

    def _segments_changed(self):
        self._segments.sort(key=lambda s: (s.start, s.end))
        self._refresh_segment_table()
        if self.var_mode.get() != "segments":
            self.var_mode.set("segments")
            self._on_mode_changed(switch_tab=False)
        else:
            self._refresh_plan()

    def _on_segment_selected(self, _=None):
        sel = self._seg_tree.selection()
        if not sel:
            return
        s = self._segments[int(sel[0])]
        for key, val in (("start", f"{s.start:.4f}"), ("end", f"{s.end:.4f}"),
                         ("step", f"{s.step:g}"), ("n", str(s.n_meas))):
            e = self._seg_entries[key]
            e.delete(0, "end")
            e.insert(0, val)

    def _read_segment_entries(self):
        e = self._seg_entries
        s = Segment(parse_float(e["start"].get(), "Start", V_MIN, V_MAX),
                    parse_float(e["end"].get(), "Ende", V_MIN, V_MAX),
                    parse_float(e["step"].get(), "Schritt", MIN_STEP_V),
                    parse_int(e["n"].get(), "Mess./Pkt", 1, 1000))
        validate_segment(s)
        return s

    def _seg_add(self):
        try:
            s = self._read_segment_entries()
        except ValueError as exc:
            messagebox.showerror("Segment", str(exc))
            return
        self._segments.append(s)
        self._segments_changed()

    def _seg_update(self):
        sel = self._seg_tree.selection()
        if not sel:
            messagebox.showinfo("Segment", "Bitte zuerst ein Segment in der "
                                           "Tabelle auswählen.")
            return
        try:
            s = self._read_segment_entries()
        except ValueError as exc:
            messagebox.showerror("Segment", str(exc))
            return
        self._segments[int(sel[0])] = s
        self._segments_changed()

    def _seg_delete(self):
        sel = self._seg_tree.selection()
        if not sel:
            return
        del self._segments[int(sel[0])]
        self._segments_changed()

    def _seg_clear(self):
        if self._segments and messagebox.askyesno("Segmente",
                                                  "Alle Segmente löschen?"):
            self._segments.clear()
            self._segments_changed()

    def _generate_plan_from_peaks(self):
        try:
            lo = parse_float(self.var_auto_lo.get(), "Bereich von", V_MIN, V_MAX)
            hi = parse_float(self.var_auto_hi.get(), "Bereich bis", V_MIN, V_MAX)
            if hi <= lo:
                raise ValueError("Bereich: „bis“ muss größer als „von“ sein")
            fine = parse_float(self.var_auto_fine.get(), "Feinschritt", MIN_STEP_V)
            coarse = parse_float(self.var_auto_coarse.get(), "Grobschritt", MIN_STEP_V)
            margin = parse_float(self.var_auto_margin.get(), "Rand um Peak", 0, 1)
            n_fine = parse_int(self.var_auto_nfine.get(), "Mess./Pkt fein", 1, 1000)
            n_coarse = parse_int(self.var_auto_ncoarse.get(), "Mess./Pkt grob", 1, 1000)
        except ValueError as exc:
            messagebox.showerror("Plan erzeugen", str(exc))
            return
        self._on_peak_energy_changed()
        peaks, e_ref = peaks_for_energy(self._peak_energy)
        in_range = [p for p in peaks if p[3] + margin > lo and p[2] - margin < hi]
        if not in_range:
            messagebox.showwarning("Plan erzeugen",
                                   "Im gewählten Bereich liegen keine erwarteten Peaks "
                                   "– es wird nur grob gescannt.")
        self._segments = auto_segments(peaks, lo, hi, fine, coarse, margin,
                                       n_fine, n_coarse)
        self._segments_changed()

    def _plan_save(self):
        if not self._segments:
            messagebox.showinfo("Plan speichern", "Keine Segmente vorhanden.")
            return
        path = filedialog.asksaveasfilename(
            title="Scan-Plan speichern", defaultextension=".json",
            filetypes=[("Scan-Plan", "*.json"), ("Alle Dateien", "*.*")],
            initialdir=self.var_save_dir.get(), initialfile="scan_plan.json")
        if not path:
            return
        data = {"format": "mass_scan_plan", "version": 1,
                "energy_eV": self._peak_energy,
                "segments": [asdict(s) for s in self._segments]}
        try:
            Path(path).write_text(json.dumps(data, indent=2), encoding="utf-8")
        except OSError as exc:
            messagebox.showerror("Plan speichern", str(exc))

    def _plan_load(self):
        path = filedialog.askopenfilename(
            title="Scan-Plan laden",
            filetypes=[("Scan-Plan", "*.json"), ("Alle Dateien", "*.*")],
            initialdir=self.var_save_dir.get())
        if not path:
            return
        try:
            segs, energy = load_plan_file(path)
        except (OSError, ValueError, KeyError, TypeError) as exc:
            messagebox.showerror("Plan laden", f"Datei ungültig:\n{exc}")
            return
        self._segments = segs
        if energy:
            self.var_energy.set(f"{energy:g}")
            self._on_peak_energy_changed()
        self._segments_changed()

    # Planvorschau ------------------------------------------------------------
    def _draw_plan_rug(self):
        if self._rug is not None:
            self._rug.remove()
            self._rug = None
        if self._plan:
            segs = [[(u, 0.0), (u, 0.03)] for u, _ in self._plan]
            self._rug = LineCollection(segs, colors=TEXT_DIM, linewidths=0.6,
                                       alpha=0.7, zorder=1,
                                       transform=self.ax.get_xaxis_transform())
            self.ax.add_collection(self._rug, autolim=False)
        self._apply_xlim()
        self._request_draw(spectrum=True, bfield=True)
        self._flush_draw(force=True)

    def _update_plan_preview(self):
        ax = self.ax_p
        ax.cla()
        self._style_axes(ax, "Control Voltage (V)", "Schrittweite (V)",
                         "Scan-Plan: Schrittweite (Striche unten = Messpunkte)",
                         small=True)
        plan = self._plan
        peaks, _ = peaks_for_energy(self._peak_energy)
        trans = ax.get_xaxis_transform()
        for label, _, a, b, color in peaks:
            ax.axvspan(a, b, color=color, alpha=0.22, linewidth=0)
            ax.text((a + b) / 2, 0.93, label, transform=trans, ha="center",
                    va="top", fontsize=6, color=color, fontweight="bold",
                    clip_on=True)
        if plan:
            u = np.array([p[0] for p in plan])
            ax.add_collection(LineCollection([[(x, 0), (x, 0.06)] for x in u],
                                             colors=TEXT_DIM, linewidths=0.5,
                                             transform=trans), autolim=False)
            if len(u) >= 2:
                d = np.diff(u)
                ax.stairs(d, u, color=ACCENT, linewidth=1.4, baseline=None)
                ax.set_yscale("log")
                dmin, dmax = d.min(), d.max()
                ax.set_ylim(dmin / 2, dmax * 3 if dmax > dmin else dmin * 4)
            pad = 0.02 * (u[-1] - u[0]) if u[-1] > u[0] else 0.01
            ax.set_xlim(u[0] - pad, u[-1] + pad)
        self.fig_p.subplots_adjust(left=0.08, right=0.99, bottom=0.24, top=0.86)
        self.canvas_p.draw_idle()

    # ═════════════════════════════════════════════════════════════════════════
    #  Scan-Logik
    # ═════════════════════════════════════════════════════════════════════════
    def _scan_running(self):
        return self._scan_thread is not None and self._scan_thread.is_alive()

    def _set_widget_enabled(self, w, enabled):
        if isinstance(w, ttk.Widget):
            w.state(["!disabled"] if enabled else ["disabled"])
        else:
            w.config(state="normal" if enabled else "disabled")

    def _set_scan_ui(self, running):
        self._running = running
        self.btn_start.state(["disabled"] if running else ["!disabled"])
        self.btn_stop.state(["!disabled"] if running else ["disabled"])
        for w in self._lock_widgets:
            self._set_widget_enabled(w, not running)
        self._on_mode_changed(switch_tab=False)

    def _start_scan(self):
        if self._running or self._scan_running():
            return
        try:
            cfg = self._compute_plan()
        except ValueError as exc:
            messagebox.showerror("Ungültige Parameter", str(exc))
            return
        daq = self._selected_daq()
        gpib = self._selected_gpib()
        if not daq:
            messagebox.showerror("Scan", "Kein DAQ-Gerät ausgewählt.")
            return
        if not SIMULATE and not gpib and self._pico is None:
            messagebox.showerror("Scan", "Keine GPIB-Adresse ausgewählt.")
            return

        plan = cfg["plan"]
        self._clear_data()
        self._active_plan = plan
        self._active_cum = np.cumsum([point_cost(n, cfg["nplc"], cfg["settle"])
                                      for _, n in plan])
        seg_mode = self.var_mode.get() == "segments"
        zero_corr = bool(self.var_zero_corr.get())
        meta = [
            "Massenspektrum-Scan (mass_scan.py, Version 2)"
            + ("  SIMULATION" if SIMULATE else ""),
            f"Start: {datetime.datetime.now().isoformat(timespec='seconds')}",
            f"DAQ: {daq}  AO: {self.var_ao_ch.get()}  AI: {self.var_ai_ch.get()}",
            f"GPIB: {gpib}  IDN: {self._pico_idn or '(wird beim Scan abgefragt)'}",
            f"Modus: {'Segmente' if seg_mode else 'gleichmaessig'}  "
            f"Punkte: {len(plan)}  geschaetzte Dauer: {fmt_duration(cfg['duration'])}",
            f"NPLC: {cfg['nplc']:g}  Einschwingzeit: {cfg['settle']:g} s  "
            f"Einschwingzeit erster Punkt: {cfg['settle_first']:g} s",
            f"Vorkonditionierung: "
            f"{'bis ' + format(cfg['precond_v'], 'g') + ' V' if cfg['precond_v'] else 'aus'}"
            f"  Zero-Korrektur: {'an' if zero_corr else 'aus'}",
            f"Rampe: {RAMP_RATE_V_S:g} V/s (Spruenge > {MAX_JUMP_V:g} V)  "
            f"Grenzen: {V_MIN:g} bis {V_MAX:g} V",
            f"Gaussmeter: {GAUSS_SAMPLES} Samples bei {GAUSS_RATE_HZ:g} Hz "
            f"({GAUSS_PERIODS} Netzperioden), vor und nach der Strommessung",
            f"Peak-Energie (Anzeige/Plan): {self._peak_energy:g} eV",
            *[f"Segment {k + 1}: start={s.start:.5f} V  ende={s.end:.5f} V  "
              f"schritt={s.step:g} V  n_meas={s.n_meas}"
              for k, s in enumerate(cfg["segments"])],
            "B_mean: Mittel aus B vor und nach der Strommessung; B_std: Streuung "
            "der Einzelsamples; B_drift = B(nach) - B(vor)",
            "I_std: Standardabweichung der Einzelmessungen; I_sem = I_std/sqrt(n); "
            "n_overflow: Ueberlaeufe (nicht gemittelt); t_s: Zeit seit Scanstart",
        ]
        try:
            self._open_csv(meta)
        except OSError as exc:
            messagebox.showerror("Speichern", f"CSV-Datei kann nicht angelegt "
                                              f"werden:\n{exc}")
            return

        params = dict(daq=daq, ao_ch=self.var_ao_ch.get(), ai_ch=self.var_ai_ch.get(),
                      gpib=gpib, pico=self._pico, plan=plan, nplc=cfg["nplc"],
                      settle=cfg["settle"], settle_first=cfg["settle_first"],
                      precond_v=cfg["precond_v"], zero_correct=zero_corr,
                      energy=self._peak_energy)
        self._stop_event.clear()
        self._scan_start_t = time.monotonic()
        self._t_first = None
        self._set_progress(0)
        self.lbl_progress.config(text="Starte …", fg=TEXT_DIM)
        self.lbl_elapsed.config(text="", fg=TEXT_DIM)
        self._set_scan_ui(running=True)
        self._notebook.select(0)
        self._scan_thread = threading.Thread(target=self._scan_worker,
                                             args=(params,), daemon=True)
        self._scan_thread.start()

    def _stop_scan(self):
        if self._running:
            self._stop_event.set()
            self.lbl_progress.config(text="Wird abgebrochen – Magnet fährt auf 0 V …",
                                     fg=WARN)

    def _scan_worker(self, p):
        """Läuft im Hintergrund-Thread. Kein Tk-Zugriff hier – nur Queue."""
        q, stop = self._queue, self._stop_event
        hw = HardwareInterface(p["daq"], p["ao_ch"], p["ai_ch"], p["gpib"],
                               energy=p["energy"])
        status, message = "error", ""
        t0 = time.monotonic()
        try:
            q.put(("status", "Verbinde Hardware …"))
            hw.connect(existing_inst=p["pico"])
            if hw.idn:
                q.put(("idn", hw.idn))
            hw.configure_picoammeter(p["nplc"], p["zero_correct"])
            hw.set_zero_check(False)
            plan = p["plan"]

            if p["precond_v"] and not stop.is_set():
                q.put(("status", f"Vorkonditionierung: 0 → {p['precond_v']:g} V → 0 …"))
                if hw.ramp_to(p["precond_v"], stop):
                    hw.ramp_to(0.0, stop)
            if not stop.is_set():
                q.put(("status", f"Fahre auf Startspannung {plan[0][0]:.3f} V …"))
                hw.ramp_to(plan[0][0], stop)
            if not stop.is_set() and p["settle_first"] > 0:
                q.put(("status", f"Einschwingen ({p['settle_first']:g} s) …"))
                stop.wait(p["settle_first"])

            total = len(plan)
            for idx, (u, n_meas) in enumerate(plan):
                if stop.is_set():
                    break
                if not hw.ramp_to(u, stop):
                    break
                if idx > 0 and stop.wait(p["settle"]):
                    break
                b1, b1s = hw.read_gaussmeter()
                i_samples = hw.read_picoampere_n(n_meas, stop)
                if stop.is_set():
                    break                       # unvollständigen Punkt verwerfen
                b2, b2s = hw.read_gaussmeter()

                finite = i_samples[np.isfinite(i_samples)]
                n_ovl = len(i_samples) - len(finite)
                if len(finite):
                    i_mean = float(finite.mean())
                    i_std = float(finite.std(ddof=1)) if len(finite) > 1 else 0.0
                    i_sem = i_std / np.sqrt(len(finite))
                else:
                    i_mean = i_std = i_sem = float("nan")
                b_mean = (b1 + b2) / 2
                b_std = float(np.sqrt((b1s ** 2 + b2s ** 2) / 2))
                q.put(("point", idx + 1, total, u, b_mean, b_std, b2 - b1,
                       i_mean, i_std, i_sem, n_meas, n_ovl, time.monotonic() - t0))
            status = "aborted" if stop.is_set() else "done"
        except Exception as exc:
            status = "error"
            message = f"{type(exc).__name__}: {exc}"
            traceback.print_exc()
        finally:
            try:
                hw.set_zero_check(True)
            except Exception:
                pass
            q.put(("status", "Fahre Magnet auf 0 V …"))
            zero_ok = False
            try:
                hw.ramp_to(0.0)                 # ohne stop_event: immer zu Ende
                zero_ok = True
            except Exception:
                try:
                    hw.set_control_voltage(0.0)
                    zero_ok = True
                except Exception:
                    pass
            hw.disconnect()
            if not zero_ok and not emergency_zero(p["daq"], p["ao_ch"]):
                q.put(("warn", "ACHTUNG: Die Magnet-Steuerspannung konnte NICHT auf "
                               "0 V gesetzt werden!\nBitte sofort am Netzgerät "
                               "prüfen."))
            q.put(("finished", status, message))

    # ── CSV ───────────────────────────────────────────────────────────────────
    def _open_csv(self, meta_lines):
        save_dir = Path(self.var_save_dir.get().strip() or Path.home() / "Documents")
        save_dir.mkdir(parents=True, exist_ok=True)
        ts = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        path = save_dir / f"mass-scan_{ts}.csv"
        f = open(path, "w", encoding="utf-8", newline="")
        for line in meta_lines:
            f.write(f"# {ascii_only(line)}\n")
        f.write(",".join(CSV_COLUMNS) + "\n")
        f.flush()
        self._csv, self._csv_failed = f, False
        self._last_save_path = path
        self.lbl_filename.config(text=f"● {path.name}\n  (wird laufend geschrieben)",
                                 fg=ACCENT)
        self._tip_filename.text = f"{path}\nKlick öffnet den Ordner"

    def _csv_write(self, text):
        if self._csv is None:
            return
        try:
            self._csv.write(text)
            self._csv.flush()
        except OSError as exc:
            self._csv_failed = True
            try:
                self._csv.close()
            except OSError:
                pass
            self._csv = None
            if not self._quitting:
                messagebox.showwarning("Speichern", f"Schreiben in die CSV-Datei "
                                       f"fehlgeschlagen:\n{exc}\n\nDie Daten bleiben "
                                       f"im Speicher und werden am Ende in den "
                                       f"Benutzerordner gesichert.")

    def _close_csv(self, status, message, elapsed):
        line = f"# Status: {STATUS_TEXT.get(status, status)}"
        if message:
            line += " - " + message.replace("\n", " ")
        self._csv_write(ascii_only(line) + "\n")
        self._csv_write(f"# Ende: {datetime.datetime.now().isoformat(timespec='seconds')}"
                        f"  Dauer: {fmt_duration(elapsed)}  Punkte: "
                        f"{len(self._voltages)}/{len(self._active_plan)}\n")
        if self._csv is not None:
            try:
                self._csv.close()
            except OSError:
                pass
            self._csv = None
        if self._csv_failed:
            return self._fallback_save(status)
        return self._last_save_path

    def _fallback_save(self, status):
        path = Path.home() / f"mass-scan_{datetime.datetime.now():%Y-%m-%d_%H-%M-%S}" \
                             f"_RETTUNG.csv"
        try:
            data = np.column_stack([np.arange(1, len(self._voltages) + 1),
                                    self._voltages, self._bfields, self._bstds,
                                    self._bdrifts, self._currents, self._stdevs,
                                    self._sems, self._nmeas])
            np.savetxt(path, data, delimiter=",",
                       header=",".join(CSV_COLUMNS[:9]), comments="",
                       footer=f"# Status: {STATUS_TEXT.get(status, status)} "
                              f"(Rettungskopie)")
            self._last_save_path = path
            return path
        except OSError:
            return None

    # ═════════════════════════════════════════════════════════════════════════
    #  Queue (GUI-Thread)
    # ═════════════════════════════════════════════════════════════════════════
    def _poll_queue(self):
        try:
            self._process_queue()
            self._flush_draw()
        finally:
            if not self._quitting or self._scan_running():
                self.after(100, self._poll_queue)

    def _process_queue(self):
        while True:
            try:
                msg = self._queue.get_nowait()
            except queue.Empty:
                return
            try:
                self._handle_message(msg)
            except Exception:
                traceback.print_exc()

    def _handle_message(self, msg):
        kind = msg[0]
        if kind == "point":
            (_, idx, total, u, b_mean, b_std, b_drift, i_mean, i_std, i_sem,
             n_meas, n_ovl, t_rel) = msg
            self._voltages.append(u)
            self._currents.append(i_mean)
            self._stdevs.append(i_std)
            self._sems.append(i_sem)
            self._bfields.append(b_mean)
            self._bstds.append(b_std)
            self._bdrifts.append(b_drift)
            self._nmeas.append(n_meas)
            self._add_table_row(idx, u, b_mean, b_std, b_drift, i_mean, i_std,
                                n_meas, n_ovl)
            self._csv_write(f"{idx},{u:.5f},{b_mean:.6g},{b_std:.4g},{b_drift:.4g},"
                            f"{i_mean:.6e},{i_std:.4e},{i_sem:.4e},{n_meas},"
                            f"{n_ovl},{t_rel:.2f}\n")
            self._update_plot()
            self._set_progress(idx / total * 100)
            self._update_time_labels(idx)
            extra = f"  ({n_ovl}× Überlauf)" if n_ovl else ""
            self.lbl_progress.config(text=f"Schritt {idx}/{total}  –  "
                                          f"U = {u:.4f} V{extra}",
                                     fg=ORANGE if n_ovl else TEXT_DIM)
        elif kind == "status":
            if not self._stop_event.is_set() or "0 V" in msg[1]:
                self.lbl_progress.config(text=msg[1], fg=TEXT_DIM)
        elif kind == "idn":
            self._pico_idn = msg[1]
            self._csv_write(f"# GPIB-IDN: {ascii_only(msg[1])}\n")
        elif kind == "warn":
            messagebox.showwarning("Achtung", msg[1])
        elif kind == "finished":
            self._on_scan_finished(msg[1], msg[2])
        elif kind == "daq_list":
            self._daq_cb["values"] = msg[1]
            if msg[1] and not self.var_daq.get():
                self.var_daq.set(msg[1][0])
        elif kind == "gpib_list":
            self._gpib_cb["values"] = msg[1]
            if msg[1] and not self.var_gpib.get():
                self.var_gpib.set(msg[1][0])
        elif kind == "gpib_connected":
            _, inst, idn = msg
            self._pico, self._pico_idn = inst, idn
            self._set_conn_status("gpib", True, idn)
        elif kind == "conn_status":
            _, device, ok, text = msg
            self._set_conn_status(device, ok, text)
            if not ok:
                messagebox.showwarning("Verbindungsfehler",
                                       f"{'DAQ' if device == 'daq' else 'GPIB'}: {text}")

    def _update_time_labels(self, idx):
        now = time.monotonic()
        txt = f"⏱ Laufzeit: {fmt_duration(now - self._scan_start_t)}"
        cum = self._active_cum
        if idx == 1:
            self._t_first = now
        elif self._t_first is not None and cum is not None and idx >= 2:
            done = cum[idx - 1] - cum[0]
            if done > 0:
                rate = (now - self._t_first) / done
                rest = (cum[-1] - cum[idx - 1]) * rate \
                    + ramp_time(self._active_plan[-1][0])
                txt += f"   ·   Rest ≈ {fmt_duration(rest)}"
        self.lbl_elapsed.config(text=txt, fg=TEXT_DIM)

    def _on_scan_finished(self, status, message):
        n, total = len(self._voltages), len(self._active_plan)
        elapsed = time.monotonic() - self._scan_start_t if self._scan_start_t else 0
        path = self._close_csv(status, message, elapsed)
        self._set_scan_ui(running=False)
        self._update_plot()
        self._flush_draw(force=True)
        self.lbl_elapsed.config(text=f"⏱ Dauer: {fmt_duration(elapsed)}",
                                fg=ACCENT2 if status == "done" else TEXT_DIM)
        if status == "done":
            self._set_progress(100)
            self.lbl_progress.config(text=f"✓ Fertig  –  {n} Punkte aufgenommen",
                                     fg=ACCENT2)
        elif status == "aborted":
            self.lbl_progress.config(text=f"■ Abgebrochen  –  {n} von {total} "
                                          f"Punkten gespeichert", fg=ORANGE)
        else:
            self.lbl_progress.config(text=f"✗ Fehler nach {n} von {total} Punkten:"
                                          f"\n{message}", fg=WARN)
        color = {"done": ACCENT2, "aborted": ORANGE}.get(status, WARN)
        if path is not None:
            self.lbl_filename.config(
                text=f"{Path(path).name}\n  ({STATUS_TEXT.get(status, status)}, "
                     f"{n} Punkte)", fg=color)
            self._tip_filename.text = f"{path}\nKlick öffnet den Ordner"
        else:
            self.lbl_filename.config(text="⚠ Daten konnten nicht gespeichert werden",
                                     fg=WARN)
        if status == "error" and not self._quitting:
            where = f" und gespeichert in:\n{path}" if path else \
                ", konnten aber NICHT gespeichert werden."
            messagebox.showerror("Hardware-Fehler",
                                 f"{message}\n\n{n} von {total} Punkten wurden "
                                 f"gemessen{where}")

    # ═════════════════════════════════════════════════════════════════════════
    #  Plot-Aktualisierung
    # ═════════════════════════════════════════════════════════════════════════
    def _request_draw(self, spectrum=True, bfield=False):
        self._plot_dirty |= spectrum
        self._b_dirty |= bfield

    def _flush_draw(self, force=False):
        now = time.monotonic()
        if not force and now - self._last_draw < DRAW_INTERVAL_S:
            return
        tab = self._notebook.index("current")
        if self._plot_dirty and tab == 0:
            self.canvas.draw_idle()
            self._plot_dirty = False
        if self._b_dirty and tab == 1:
            self.canvas_b.draw_idle()
            self._b_dirty = False
        self._last_draw = now

    @staticmethod
    def _set_ylim(ax, lo, hi, log):
        lo, hi = np.asarray(lo, float), np.asarray(hi, float)
        ok = np.isfinite(lo) & np.isfinite(hi)
        lo, hi = lo[ok], hi[ok]
        if not len(lo):
            return
        if log:
            pos = lo[lo > 0]
            if not len(pos):
                return
            ymin, ymax = pos.min() / 1.5, max(hi.max(), pos.min()) * 1.5
        else:
            ymin, ymax = lo.min(), hi.max()
            pad = 0.05 * (ymax - ymin) or 0.05 * abs(ymax) or 1e-12
            ymin, ymax = ymin - pad, ymax + pad
        ax.set_ylim(ymin, ymax)

    def _apply_xlim(self):
        lo, hi = [], []
        if self._plan:
            lo.append(self._plan[0][0])
            hi.append(self._plan[-1][0])
        if self._voltages:
            lo.append(min(self._voltages))
            hi.append(max(self._voltages))
        if not lo:
            return
        a, b = min(lo), max(hi)
        pad = 0.02 * (b - a) if b > a else 0.01
        self.ax.set_xlim(a - pad, b + pad)
        self.ax_b.set_xlim(a - pad, b + pad)

    def _update_plot(self):
        v = np.asarray(self._voltages, float)
        i = np.asarray(self._currents, float)
        s = np.nan_to_num(np.asarray(self._stdevs, float))
        if self._band_i is not None:
            self._band_i.remove()
            self._band_i = None
        ok = np.isfinite(i)
        if self._log_scale:
            m = ok & (i > 0)
            vv, ii, ss = v[m], i[m], s[m]
            lo = np.where(ii - ss > 0, ii - ss, ii * 0.5)
        else:
            vv, ii, ss = v[ok], i[ok], s[ok]
            lo = ii - ss
        hi = ii + ss
        self._ln_i.set_data(vv, ii)
        self._err_i.set_segments([[(x, a), (x, b)] for x, a, b in zip(vv, lo, hi)])
        if len(vv):
            if not self._log_scale:
                self._band_i = self.ax.fill_between(vv, lo, hi, alpha=0.25,
                                                    color=ACCENT, linewidth=0,
                                                    zorder=2)
            self._set_ylim(self.ax, lo, hi, self._log_scale)
        else:
            self.ax.set_ylim(*((1e-12, 1e-8) if self._log_scale else (0, 1e-8)))

        # Magnetfeld
        b = np.asarray(self._bfields, float)
        bs = np.nan_to_num(np.asarray(self._bstds, float))
        if self._band_b is not None:
            self._band_b.remove()
            self._band_b = None
        okb = np.isfinite(b)
        vb, bb, sb = v[okb], b[okb], bs[okb]
        self._ln_b.set_data(vb, bb)
        self._err_b.set_segments([[(x, y - e), (x, y + e)] for x, y, e in zip(vb, bb, sb)])
        if len(vb):
            self._band_b = self.ax_b.fill_between(vb, bb - sb, bb + sb, alpha=0.2,
                                                  color="#f43f5e", linewidth=0,
                                                  zorder=2)
            self._set_ylim(self.ax_b, bb - sb, bb + sb, False)
        self._apply_xlim()
        self._request_draw(spectrum=True, bfield=True)

    def _add_table_row(self, idx, u, b_mean, b_std, b_drift, i_mean, i_std,
                       n_meas, n_ovl):
        tags = ("even" if idx % 2 == 0 else "odd",) + (("ovl",) if n_ovl else ())
        self.tree.insert("", "end", values=(
            idx, f"{u:.4f}", f"{b_mean:.4f}", f"{b_std:.4f}", f"{b_drift:+.4f}",
            f"{i_mean:.4e}", f"{i_std:.4e}", n_meas), tags=tags)
        children = self.tree.get_children()
        if children:
            self.tree.see(children[-1])

    def _set_yscale(self, log):
        if log == self._log_scale:
            return
        self._log_scale = log
        if log:
            self._set_toggle(self.btn_log, self.btn_lin)
            self.ax.set_ylim(1e-12, 1e-8)       # positive Grenzen vor Log-Umschaltung
            try:
                self.ax.set_yscale("log", nonpositive="mask")
            except TypeError:                   # ältere matplotlib-Versionen
                self.ax.set_yscale("log", nonposy="mask")
        else:
            self._set_toggle(self.btn_lin, self.btn_log)
            self.ax.set_yscale("linear")
        self._update_plot()
        self._flush_draw(force=True)

    def _set_peaks(self, show):
        self._show_peaks = show
        if show:
            self._set_toggle(self.btn_peaks_on, self.btn_peaks_off, ACCENT2)
        else:
            self._set_toggle(self.btn_peaks_off, self.btn_peaks_on)
        self._draw_peak_markers()
        self._request_draw()
        self._flush_draw(force=True)

    def _set_mq_axis(self, show):
        self._show_mq = show
        if show:
            self._set_toggle(self.btn_mq_on, self.btn_mq_off, ACCENT2)
        else:
            self._set_toggle(self.btn_mq_off, self.btn_mq_on)
        self._refresh_mq_axis()
        self._request_draw()
        self._flush_draw(force=True)

    def _on_peak_energy_changed(self, *_):
        try:
            e = parse_float(self.var_energy.get(), "Energie", 1)
        except ValueError:
            self.var_energy.set(f"{self._peak_energy:g}")
            return
        if e == self._peak_energy:
            return
        self._peak_energy = e
        self.var_energy.set(f"{e:g}")
        self._draw_peak_markers()
        self._refresh_mq_axis()
        self._update_plan_preview()
        self._request_draw()
        self._flush_draw(force=True)

    def _draw_peak_markers(self):
        for a in self._peak_artists:
            try:
                a.remove()
            except Exception:
                pass
        self._peak_artists = []
        if not self._show_peaks:
            return
        peaks, e_ref = peaks_for_energy(self._peak_energy)
        trans = self.ax.get_xaxis_transform()
        offsets = [0.97, 0.90, 0.83, 0.76, 0.69, 0.62, 0.55]
        for idx, (label, _, a, b, color) in enumerate(peaks):
            self._peak_artists.append(self.ax.axvspan(a, b, alpha=0.18, color=color,
                                                      linewidth=0, zorder=0))
            mid = (a + b) / 2
            self._peak_artists.append(self.ax.axvline(mid, color=color, linewidth=1.0,
                                                      linestyle="--", alpha=0.7,
                                                      zorder=1))
            self._peak_artists.append(self.ax.text(
                mid, offsets[idx % len(offsets)], label, transform=trans,
                color=color, fontsize=7, fontweight="bold", ha="center",
                va="center", clip_on=True, zorder=5,
                bbox=dict(boxstyle="round,pad=0.2", fc=BG2, ec=color, alpha=0.85,
                          linewidth=0.8)))
        if e_ref is not None:
            self._peak_artists.append(self.ax.text(
                0.01, 0.99, f"Peaks aus {e_ref:g} eV mit √E skaliert",
                transform=self.ax.transAxes, fontsize=7, color=ORANGE,
                ha="left", va="top"))

    def _refresh_mq_axis(self):
        if self._secax is not None:
            try:
                self._secax.remove()
            except Exception:
                self._secax.set_visible(False)
            self._secax = None
        if self._show_mq:
            k = fit_mq_constant(self._peak_energy)
            if k:
                e = self._peak_energy

                def fwd(u):
                    return (np.clip(np.asarray(u, float), 0, None) / k) ** 2 / e

                def inv(mq):
                    return k * np.sqrt(np.clip(np.asarray(mq, float), 0, None) * e)

                self._secax = self.ax.secondary_xaxis("top", functions=(fwd, inv))
                self._secax.set_xlabel(f"m/q (u/e) – geschätzt, {e:g} eV",
                                       fontsize=8, color=TEXT_DIM)
                self._secax.tick_params(colors=TEXT_DIM, labelsize=8)
        self.ax.set_title("Massenspektrum – Live", color=TEXT, fontsize=10,
                          pad=8)

    # ═════════════════════════════════════════════════════════════════════════
    #  Daten, Ordner, Zurücksetzen, Beenden
    # ═════════════════════════════════════════════════════════════════════════
    def _clear_data(self):
        for lst in (self._voltages, self._currents, self._stdevs, self._sems,
                    self._bfields, self._bstds, self._bdrifts, self._nmeas):
            lst.clear()
        self.tree.delete(*self.tree.get_children())
        self._update_plot()
        self._flush_draw(force=True)

    def _browse_save_dir(self):
        folder = filedialog.askdirectory(title="Speicherordner wählen",
                                         initialdir=self.var_save_dir.get())
        if folder:
            self.var_save_dir.set(folder)

    def _open_save_dir(self, _=None):
        path = self._last_save_path
        try:
            if path is not None and Path(path).exists():
                if sys.platform == "win32":
                    subprocess.Popen(f'explorer /select,"{Path(path)}"')
                    return
                folder = Path(path).parent
            else:
                folder = Path(self.var_save_dir.get())
            if not folder.is_dir():
                messagebox.showinfo("Speicherordner",
                                    f"Ordner existiert (noch) nicht:\n{folder}")
                return
            if sys.platform == "win32":
                os.startfile(folder)
            elif sys.platform == "darwin":
                subprocess.Popen(["open", str(folder)])
            else:
                subprocess.Popen(["xdg-open", str(folder)])
        except OSError as exc:
            messagebox.showerror("Speicherordner", str(exc))

    def _reset(self):
        if self._running:
            return
        if messagebox.askyesno("Zurücksetzen", "Angezeigte Messdaten löschen?\n"
                                               "(Gespeicherte CSV-Dateien bleiben.)"):
            self._clear_data()
            self._set_progress(0)
            self.lbl_progress.config(text="Bereit", fg=TEXT_DIM)
            self.lbl_elapsed.config(text="", fg=TEXT_DIM)
            self._refresh_plan()

    def _quit(self):
        """Sauber beenden – auch unter Spyder. Ein laufender Scan wird vorher
        abgebrochen und der Magnet auf 0 V heruntergefahren."""
        if self._quitting:
            return
        if self._scan_running():
            if not messagebox.askyesno(
                    "Programm beenden",
                    "Ein Scan läuft noch.\n\nScan abbrechen, Magnet auf 0 V "
                    "herunterfahren und dann beenden?"):
                return
            self._quitting = True
            self._stop_event.set()
            self.lbl_progress.config(text="Beende – Magnet wird auf 0 V gefahren …",
                                     fg=WARN)
            self._quit_deadline = time.monotonic() + QUIT_TIMEOUT_S
            self.after(100, self._finish_quit)
        else:
            self._quitting = True
            self._finish_quit()

    def _finish_quit(self):
        if self._scan_running():
            if time.monotonic() < self._quit_deadline:
                self.after(100, self._finish_quit)
                return
            # Thread hängt: Notfall-Nullsetzen versuchen
            if not emergency_zero(self._selected_daq(), self.var_ao_ch.get()):
                messagebox.showwarning(
                    "Achtung", "Der Scan-Thread hat nicht rechtzeitig beendet.\n"
                               "Die Magnet-Steuerspannung ist evtl. NICHT 0 V – "
                               "bitte am Netzgerät prüfen!")
        self._process_queue()                  # „finished“ verarbeiten, CSV schließen
        if self._csv is not None:
            self._close_csv("aborted", "Programm beendet", 0)
        if self._pico is not None:
            try:
                self._pico.close()
            except Exception:
                pass
        self.destroy()
        os._exit(0)


def load_plan_file(path):
    """Liest einen gespeicherten Scan-Plan. Rückgabe (Segmente, Energie|None)."""
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if data.get("format") != "mass_scan_plan":
        raise ValueError("kein mass_scan-Plan")
    segs = [Segment(float(d["start"]), float(d["end"]), float(d["step"]),
                    int(d["n_meas"])) for d in data["segments"]]
    for k, s in enumerate(segs):
        validate_segment(s, k + 1)
    energy = data.get("energy_eV")
    return sorted(segs, key=lambda s: (s.start, s.end)), \
        (float(energy) if energy else None)


# ═══════════════════════════════════════════════════════════════════════════════
if __name__ == "__main__":
    app = MassScanApp()
    app.protocol("WM_DELETE_WINDOW", app._quit)
    app.mainloop()
