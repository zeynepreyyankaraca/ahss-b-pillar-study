"""
AHSS material selection for an automotive B-pillar: DP600 vs. DP980.

Reproduces every number in the report from the manufacturer specification
limits, using only the Python standard library.

    python analysis/analysis.py

Models (idealized, see report Section 3):
  mass                 m   = rho * A * t
  plate stiffness      D   ~ E * t^3                      (same E for both grades)
  plastic moment       Mp  ~ sigma_y * t^2
  mean crush force     Pm  ~ sigma_0 * t^(5/3),  sigma_0 = (sigma_y + sigma_u) / 2
  elastic buckling     scr ~ E * (t / b)^2
"""

# ---------------------------------------------------------------- inputs
RHO = 7850.0      # kg/m^3, both grades
AREA = 0.25       # m^2, idealized sheet
T0 = 1.5          # mm, DP600 reference thickness
T1 = 1.2          # mm, DP980 study thickness

# ArcelorMittal specification limits (MPa, %)
SPEC = {
    "DP600": {"ys": (330, 430), "uts": (590, 700), "a80": 20},   # CR330Y590T-DP
    "DP980": {"ys": (590, 740), "uts": (980, 1130), "a80": 10},  # CR590Y980T-DP-LCE
}

# Indicative scenario scores (report Section 6.2), scale 1-5
WEIGHTS = {"Crashworthiness": 40, "Formability": 25, "Lightweighting": 20, "Cost": 15}
SCORES = {
    "Crashworthiness": (3, 4),
    "Formability": (4, 2),
    "Lightweighting": (2, 4),
    "Cost": (3, 3),
}


def pct(x):
    return f"{x * 100:+.1f}%"


def mass(t_mm):
    return RHO * AREA * t_mm / 1000.0


def main():
    p6, p9 = SPEC["DP600"], SPEC["DP980"]

    # ---- 1. mechanical comparison
    mid6 = sum(p6["uts"]) / 2
    mid9 = sum(p9["uts"]) / 2
    print("1. Mechanical properties (specification)")
    print(f"   UTS midpoint        {mid6:.0f} -> {mid9:.0f} MPa   {pct(mid9 / mid6 - 1)}")
    print(f"   min. yield strength {p6['ys'][0]} -> {p9['ys'][0]} MPa   {pct(p9['ys'][0] / p6['ys'][0] - 1)}")
    print(f"   min. UTS            {p6['uts'][0]} -> {p9['uts'][0]} MPa   {pct(p9['uts'][0] / p6['uts'][0] - 1)}")
    print(f"   min. A80            {p6['a80']} -> {p9['a80']} %")
    print(f"   yield ratio (min)   {p6['ys'][0] / p6['uts'][0]:.2f} -> {p9['ys'][0] / p9['uts'][0]:.2f}")

    # ---- 2. reference scenario and sensitivity
    print("\n2. Thickness sensitivity (reference 1.5 mm)")
    print("   t [mm]   mass [kg]   mass red.   stiffness loss   ratio")
    for t in (1.1, 1.2, 1.3, 1.4, 1.5):
        r = t / T0
        rm, ld = 1 - r, 1 - r ** 3
        ratio = f"{ld / rm:.2f}" if rm else "  -"
        print(f"   {t:.1f}      {mass(t):.3f}       {rm * 100:5.1f}%        {ld * 100:5.1f}%       {ratio}")
    print(f"   1.5 -> 1.2 mm saves {mass(T0) - mass(T1):.3f} kg per sheet")

    # ---- 3. strength-equivalent thickness (specified minima)
    ys0, ys1 = p6["ys"][0], p9["ys"][0]
    s00 = (p6["ys"][0] + p6["uts"][0]) / 2
    s01 = (p9["ys"][0] + p9["uts"][0]) / 2
    t_mp = T0 * (ys0 / ys1) ** 0.5
    t_pm = T0 * (s00 / s01) ** 0.6
    print("\n3. Strength-equivalent DP980 thickness")
    for name, t in (("stiffness", T0), ("plastic moment", t_mp), ("crush force", t_pm)):
        print(f"   {name:15s} {t:.3f} mm   mass saving {(1 - t / T0) * 100:4.1f}%   stiffness loss {(1 - (t / T0) ** 3) * 100:4.1f}%")
    r = T1 / T0
    print(f"   at {T1} mm: Mp {pct(ys1 / ys0 * r ** 2 - 1)}, Pm {pct(s01 / s00 * r ** (5 / 3) - 1)}, "
          f"stiffness {pct(r ** 3 - 1)}, buckling {pct(r ** 2 - 1)}")

    # ---- 4. weighted selection and weight sensitivity
    def score(w, g):
        return sum(w[k] * SCORES[k][g] for k in w) / 100

    s0, s1 = score(WEIGHTS, 0), score(WEIGHTS, 1)
    print("\n4. Indicative weighted score")
    print(f"   DP600 {s0:.2f}   DP980 {s1:.2f}   difference {s1 - s0:+.2f}")
    print("   break-even weight (others rescaled proportionally):")
    total = sum(WEIGHTS[k] * (SCORES[k][1] - SCORES[k][0]) for k in WEIGHTS)
    for k, w in WEIGHTS.items():
        a = SCORES[k][1] - SCORES[k][0]
        rest = total - w * a
        denom = a - rest / (100 - w)
        x = (-100 * rest / (100 - w)) / denom if denom else None
        out = f"{x:.1f}%" if x is not None and 0 <= x < 100 else "no reversal"
        print(f"   {k:16s} {out}")


if __name__ == "__main__":
    main()
