"""
Resonant inductive wireless power transfer simulation.

Two coupled LC tanks: primary driven by V_s(t) = V0 cos(wt), secondary feeds a
resistive load R_load that approximates a rectifier+LED.

State vector x = [q1, i1, q2, i2]:
    dq1/dt = i1
    dq2/dt = i2
    [[L1, M], [M, L2]] [di1/dt; di2/dt] =
        [ V_s - R1*i1 - q1/C1 ;
         -(R2+R_load)*i2 - q2/C2 ]

We invert the 2x2 inductance matrix once per RHS evaluation.
"""

import os
import numpy as np
from scipy.integrate import solve_ivp
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# ---------------------------------------------------------------------------
# Default parameters
# ---------------------------------------------------------------------------
L1_DEFAULT = 20e-6          # 20 uH
L2_DEFAULT = 20e-6
F0_DEFAULT = 1.0e6          # 1 MHz resonance
# Choose C so that 1/sqrt(LC) = 2 pi f0
C_DEFAULT = 1.0 / ((2 * np.pi * F0_DEFAULT) ** 2 * L1_DEFAULT)

DEFAULT_PARAMS = {
    "L1": L1_DEFAULT,
    "L2": L2_DEFAULT,
    "C1": C_DEFAULT,
    "C2": C_DEFAULT,
    "R1": 0.5,
    "R2": 0.5,
    "R_load": 50.0,
    "k": 0.15,
    "V0": 10.0,
    "omega": 2 * np.pi * F0_DEFAULT,
}

FIG_DIR = "/Users/naoki/dev/lab/verx2/ver-11/figures"


# ---------------------------------------------------------------------------
# Core simulator
# ---------------------------------------------------------------------------
def _build_rhs(params):
    L1 = params["L1"]
    L2 = params["L2"]
    C1 = params["C1"]
    C2 = params["C2"]
    R1 = params["R1"]
    R2 = params["R2"]
    R_load = params["R_load"]
    k = params["k"]
    V0 = params["V0"]
    omega = params["omega"]

    M = k * np.sqrt(L1 * L2)
    Lmat = np.array([[L1, M], [M, L2]])
    Linv = np.linalg.inv(Lmat)
    R2_eff = R2 + R_load

    def rhs(t, x):
        q1, i1, q2, i2 = x
        Vs = V0 * np.cos(omega * t)
        # RHS of the inductive equations (before inverting L-matrix)
        b1 = Vs - R1 * i1 - q1 / C1
        b2 = -R2_eff * i2 - q2 / C2
        di = Linv @ np.array([b1, b2])
        return [i1, di[0], i2, di[1]]

    return rhs


def simulate(params, t_end, n_points=20000, rtol=1e-8, atol=1e-10):
    """Integrate the 4-state coupled LC system with RK45.

    Returns dict with keys: t, q1, i1, q2, i2, params.
    """
    rhs = _build_rhs(params)
    t_eval = np.linspace(0.0, t_end, n_points)
    # Max step tied to driving period so RK45 resolves the oscillation
    T = 2 * np.pi / params["omega"]
    sol = solve_ivp(
        rhs,
        (0.0, t_end),
        [0.0, 0.0, 0.0, 0.0],
        method="RK45",
        t_eval=t_eval,
        rtol=rtol,
        atol=atol,
        max_step=T / 20,
    )
    if not sol.success:
        raise RuntimeError(f"solve_ivp failed: {sol.message}")
    return {
        "t": sol.t,
        "q1": sol.y[0],
        "i1": sol.y[1],
        "q2": sol.y[2],
        "i2": sol.y[3],
        "params": dict(params),
    }


# ---------------------------------------------------------------------------
# Steady-state amplitude via phasor analysis (fast, for sweeps)
# ---------------------------------------------------------------------------
def steady_state_currents(params):
    """Analytic phasor solution at angular frequency omega.

    Using complex impedances:
        Z1 = R1 + j(w L1 - 1/(w C1))
        Z2 = (R2+R_load) + j(w L2 - 1/(w C2))
        Coupled: Z1 I1 + jwM I2 = V0
                 jwM I1 + Z2 I2 = 0
    => I1 = V0 * Z2 / (Z1 Z2 + (wM)^2)
       I2 = -jwM * V0 / (Z1 Z2 + (wM)^2)
    """
    L1 = params["L1"]; L2 = params["L2"]
    C1 = params["C1"]; C2 = params["C2"]
    R1 = params["R1"]; R2 = params["R2"]; R_load = params["R_load"]
    k = params["k"]; V0 = params["V0"]; w = params["omega"]

    M = k * np.sqrt(L1 * L2)
    Z1 = R1 + 1j * (w * L1 - 1.0 / (w * C1))
    Z2 = (R2 + R_load) + 1j * (w * L2 - 1.0 / (w * C2))
    denom = Z1 * Z2 + (w * M) ** 2
    I1 = V0 * Z2 / denom
    I2 = -1j * w * M * V0 / denom
    return I1, I2


# ---------------------------------------------------------------------------
# Plot 1: frequency sweep with frequency splitting
# ---------------------------------------------------------------------------
def plot_freq_sweep(out_path):
    base = dict(DEFAULT_PARAMS)
    omega0 = 1.0 / np.sqrt(base["L1"] * base["C1"])
    ratios = np.linspace(0.7, 1.3, 601)
    ks = [0.05, 0.15, 0.3]

    plt.figure(figsize=(8, 5))
    for k in ks:
        powers = np.empty_like(ratios)
        for idx, r in enumerate(ratios):
            p = dict(base)
            p["k"] = k
            p["omega"] = r * omega0
            _, I2 = steady_state_currents(p)
            powers[idx] = 0.5 * np.abs(I2) ** 2 * p["R_load"]  # avg power
        plt.plot(ratios, powers * 1e3, label=f"k = {k}")

    plt.xlabel(r"$\omega / \omega_0$")
    plt.ylabel("Power delivered to load [mW]")
    plt.title("Frequency sweep: power to LED load vs drive frequency")
    plt.axvline(1.0, color="gray", ls=":", lw=0.8)
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(out_path, dpi=140)
    plt.close()


# ---------------------------------------------------------------------------
# Plot 2: time-domain at resonance, k = 0.15
# ---------------------------------------------------------------------------
def plot_time_domain(out_path):
    p = dict(DEFAULT_PARAMS)
    p["k"] = 0.15
    omega0 = 1.0 / np.sqrt(p["L1"] * p["C1"])
    p["omega"] = omega0

    # Simulate for ~40 periods so transient decays and steady state emerges
    T = 2 * np.pi / omega0
    t_end = 40 * T
    res = simulate(p, t_end, n_points=8000)

    t_us = res["t"] * 1e6
    fig, ax = plt.subplots(2, 1, figsize=(9, 6), sharex=True)
    ax[0].plot(t_us, res["i1"], color="tab:blue", lw=0.9)
    ax[0].set_ylabel("Primary i1 [A]")
    ax[0].set_title(f"Time-domain at resonance (f0 = 1 MHz, k = {p['k']})")
    ax[0].grid(True, alpha=0.3)

    ax[1].plot(t_us, res["i2"], color="tab:red", lw=0.9)
    ax[1].set_ylabel("Secondary i2 [A]")
    ax[1].set_xlabel("Time [us]")
    ax[1].grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig(out_path, dpi=140)
    plt.close()


# ---------------------------------------------------------------------------
# Plot 3: efficiency vs k*Q
# ---------------------------------------------------------------------------
def plot_efficiency(out_path):
    """Efficiency eta = P_load / P_source at resonance, swept vs k*Q.

    We vary k and hold Q = w0 L / R_coil fixed by our component choices. Then
    kQ grows linearly with k. For the asymptote, we also show the analytic
    small-load-limit curve eta = (kQ)^2 / (1 + (kQ)^2) which applies when the
    coil losses dominate secondary dissipation.

    In our circuit the LED load is large (R_load=50) compared with R2=0.5, so
    the "useful" efficiency is the fraction of secondary dissipation deposited
    in R_load: eta_useful = R_load / (R2 + R_load) * eta_transfer. We plot the
    transfer efficiency (primary -> secondary total) to show the kQ asymptote.
    """
    base = dict(DEFAULT_PARAMS)
    omega0 = 1.0 / np.sqrt(base["L1"] * base["C1"])
    base["omega"] = omega0

    # Q based on primary coil loss only (coil Q), as is standard for kQ metric.
    Q = omega0 * base["L1"] / base["R1"]

    k_values = np.linspace(0.001, 0.6, 200)
    eta_sim = np.empty_like(k_values)
    eta_load = np.empty_like(k_values)
    kQ = k_values * Q

    for idx, k in enumerate(k_values):
        p = dict(base)
        p["k"] = k
        I1, I2 = steady_state_currents(p)
        # Time-averaged powers: 0.5 * |I|^2 * R
        P_R1 = 0.5 * np.abs(I1) ** 2 * p["R1"]
        P_R2 = 0.5 * np.abs(I2) ** 2 * p["R2"]
        P_load = 0.5 * np.abs(I2) ** 2 * p["R_load"]
        P_src = P_R1 + P_R2 + P_load
        eta_sim[idx] = (P_R2 + P_load) / P_src       # primary -> secondary
        eta_load[idx] = P_load / P_src               # primary -> load only

    # Analytic asymptote (coil-loss-only limit)
    eta_asymp = kQ ** 2 / (1.0 + kQ ** 2)

    plt.figure(figsize=(8, 5))
    plt.plot(kQ, eta_sim, label="sim: transfer efficiency", lw=2)
    plt.plot(kQ, eta_load, label="sim: power to load / source", lw=2, ls="--")
    plt.plot(kQ, eta_asymp, label=r"$(kQ)^2 / (1+(kQ)^2)$ asymptote",
             color="k", ls=":", lw=1.2)
    plt.axhline(1.0, color="gray", lw=0.6)
    plt.xlabel("k * Q")
    plt.ylabel("Efficiency")
    plt.title(f"Efficiency vs kQ (Q = {Q:.1f})")
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(out_path, dpi=140)
    plt.close()


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def main():
    os.makedirs(FIG_DIR, exist_ok=True)

    print("Parameters:")
    for k, v in DEFAULT_PARAMS.items():
        print(f"  {k} = {v}")
    f0 = 1.0 / (2 * np.pi * np.sqrt(DEFAULT_PARAMS["L1"] * DEFAULT_PARAMS["C1"]))
    Q = 2 * np.pi * f0 * DEFAULT_PARAMS["L1"] / DEFAULT_PARAMS["R1"]
    print(f"  -> f0 = {f0/1e6:.4f} MHz, coil Q = {Q:.1f}")

    # 1. Frequency sweep
    print("Generating freq_sweep.png ...")
    plot_freq_sweep(os.path.join(FIG_DIR, "freq_sweep.png"))

    # 2. Time-domain
    print("Generating time_domain.png ...")
    plot_time_domain(os.path.join(FIG_DIR, "time_domain.png"))

    # 3. Efficiency vs kQ
    print("Generating efficiency_vs_kQ.png ...")
    plot_efficiency(os.path.join(FIG_DIR, "efficiency_vs_kQ.png"))

    print("Done. Figures saved in", FIG_DIR)


if __name__ == "__main__":
    main()
