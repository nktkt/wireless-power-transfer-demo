# Wireless Power Transfer — Lighting an LED via Resonant Coupling

An educational, self-contained exploration of the classic two-coil wireless power transfer (WPT) demonstration: a primary LC tank driven by an AC source delivers energy across an air gap to a secondary LC tank that lights an LED.

The project includes a theory write-up, a numerical simulator of the coupled resonant circuits, and an interactive browser demo you can open with a double-click.

## Contents

| File | What it is |
| --- | --- |
| `THEORY.md` | Physics and circuit-theory write-up (Japanese, with LaTeX math). Covers Faraday's law, mutual inductance, resonance and Q factor, the coupled-RLC model, the `kQ` figure of merit, a worked 1 MHz / 10 cm example, circuit diagrams, and safety notes. |
| `simulate.py` | Python numerical simulation. Integrates the 4-state coupled ODE `(q₁, i₁, q₂, i₂)` with `scipy.integrate.solve_ivp` (RK45), plus a fast analytic phasor solver for frequency sweeps. Produces the three figures below. |
| `demo.html` | Single-file interactive browser demo. No external dependencies. Sliders for frequency, coupling `k`, and quality factor `Q`; live SVG field-line animation; LED glows with delivered power; inline transfer-function plot. |
| `figures/freq_sweep.png` | Power delivered to the load vs. frequency, for three coupling values. Shows peak broadening and the onset of frequency splitting as `k` grows. |
| `figures/time_domain.png` | Primary and secondary currents settling to steady state when driven at resonance (`f₀ = 1 MHz`, `k = 0.15`). |
| `figures/efficiency_vs_kQ.png` | Transfer efficiency `η` vs. `kQ`, with the canonical `η ≈ (kQ)² / (1 + (kQ)²)` asymptote. |

## Physics in one paragraph

Two coils share a small mutual inductance `M`. Each coil is paired with a capacitor, forming an LC tank tuned to the same resonant frequency `ω₀ = 1/√(LC)`. At resonance, the inductive and capacitive reactances cancel, so even a weak magnetic coupling `k = M/√(L₁L₂)` can drive a large current in the secondary — provided the circuits are high-`Q` enough that the energy stored per cycle dominates the energy dissipated. The product `kQ` is the fundamental figure of merit: efficiency approaches unity as `kQ → ∞`, and above `kQ ≈ 1` the system enters the over-coupled regime where the single resonant peak splits into two.

## Quickstart

### Browser demo

```sh
open demo.html          # macOS
xdg-open demo.html      # Linux
```

No build step, no server. Drag the sliders and watch the LED.

### Python simulation

```sh
python3 -m venv .venv && source .venv/bin/activate
pip install numpy scipy matplotlib
python3 simulate.py
```

Regenerates all three PNGs under `figures/`.

## Parameters used throughout

| Symbol | Value | Meaning |
| --- | --- | --- |
| `L₁ = L₂` | 20 µH | Coil self-inductance |
| `C` | ≈ 1.27 nF | Tuning capacitor (chosen so `f₀ = 1 MHz`) |
| `f₀` | 1 MHz | Resonant frequency |
| `R₁ = R₂` | 0.5 Ω | Coil series resistance (ohmic losses) |
| `R_load` | 50 Ω | Load — the rectifier + LED, approximated as resistive |
| `k` | 0.05 – 0.3 | Coupling coefficient (a function of coil geometry and distance) |

## References

- A. Kurs et al., "Wireless Power Transfer via Strongly Coupled Magnetic Resonances", *Science* **317**, 83 (2007). The paper that launched modern resonant WPT research (the MIT / WiTricity work).
- N. Tesla, "Apparatus for Transmitting Electrical Energy", US Patent 1,119,732 (1914). Historical context.
- A. Karalis, J. D. Joannopoulos, M. Soljačić, "Efficient wireless non-radiative mid-range energy transfer", *Ann. Phys.* **323**, 34 (2008).

## Safety

Do not naively scale this demo to higher power. High-`Q` resonators develop large voltages across their capacitors (`Q` times the source voltage), and stray magnetic fields at MHz frequencies are subject to regulatory exposure limits (e.g. ICNIRP guidelines, and in Japan 電波法 / Radio Act restrictions on unlicensed emissions). Keep drive power to the milliwatt range for a benchtop LED demo.

## License

MIT.
