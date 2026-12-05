
import numpy as np
import matplotlib.pyplot as plt

# Page 1: the package's thermal resistance from Hamann et al. 2007 (93 K for a 25 W core)
R_th = 93.0 / 25.0  # K/W
T_room = 298.15     # K (25 C room, as on scene 8 card from slides)

# Vodenicarevic et al. 2017, Eq. (2): F_max = (3/2) f0 exp(-dE / kB T)
f0 = 1e9                    # Hz (attempt frequency)
dE_over_kB = 12.58 * 300.0  # K (their measured barrier, 12.58 kB T0 with T0 = 300 K)

# Scene 1 card: the clock throttles at a junction limit of about 100 to 105 C
T_throttle_lo = 100.0 + 273.15 # K
T_throttle_hi = 105.0 + 273.15 # K

def core_temperature(P):
    return T_room + R_th * P # Delta T = R_th P (week 4, slide 8)

def bit_rate(T):
    return 1.5 * f0 * np.exp(-dE_over_kB / T) # random bits per second from one MTJ

P = np.linspace(0.0, 30.0, 400) # core power, W
F = bit_rate(core_temperature(P))

P_lo = (T_throttle_lo - T_room) / R_th # power at which the throttle starts
P_hi = (T_throttle_hi - T_room) / R_th # power at the junction limit
F_idle = bit_rate(T_room)
F_lo = bit_rate(T_throttle_lo)
F_hi = bit_rate(T_throttle_hi)
F_25 = bit_rate(core_temperature(25.0))

print(f"idle: {F_idle:.0f} bit/s")
print(f"throttle starts at {P_lo:.1f} W: {F_lo:.0f} bit/s ({F_lo / F_idle:.1f}x)")
print(f"junction limit at {P_hi:.1f} W: {F_hi:.0f} bit/s ({F_hi / F_idle:.1f}x)")
print(f"Hamann's 25 W core: {F_25:.0f} bit/s ({F_25 / F_idle:.1f}x), not reachable")

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
    "font.size": 8,
    "axes.linewidth": 0.8,
})

fig, ax = plt.subplots(figsize=(3.4, 2.5), dpi=300)

# The throttle band and the power range a real core never reaches
ax.axvspan(P_lo, P_hi, color="#bdbdbd", lw=0, zorder=0)
ax.axvspan(P_hi, P[-1], color="#eeeeee", lw=0, zorder=0)
ax.text(P_lo - 0.4, 2.2e3, "throttle band\n100 to 105 °C", ha="right", va="bottom", fontsize=6.5, color="#444444")
ax.text(25.8, 2.2e3, "clock\nthrottled", ha="center", va="bottom", fontsize=6.5, color="#777777")

# The bit rate: solid where the core can run, dashed past the limit
ok = P <= P_hi
ax.semilogy(P[ok], F[ok], color="#2b5c8f", lw=2.0)
ax.semilogy(P[~ok], F[~ok], color="#2b5c8f", lw=1.6, ls="--")

# Three marked points: idle, the junction limit, and Hamann's 25 W core
ax.plot(0.0, F_idle, "o", color="#2b5c8f", ms=4.5, zorder=4, clip_on=False)
ax.annotate(f"idle: {F_idle / 1e3:.1f} kbit/s", (0.0, F_idle), xytext=(6, -2),
            textcoords="offset points", fontsize=7, va="top")
ax.plot(P_hi, F_hi, "o", color="#2b5c8f", ms=4.5, zorder=4)
ax.annotate(f"{F_hi / 1e3:.0f} kbit/s\n({F_hi / F_idle:.1f}× idle)", (P_hi, F_hi), xytext=(-8, 4),
            textcoords="offset points", fontsize=7, ha="right", va="bottom", fontweight="bold")
ax.plot(25.0, F_25, "o", mfc="white", mec="#2b5c8f", ms=4.5, zorder=4)
ax.annotate("25 W core\n(118 °C)", (25.0, F_25), xytext=(4, 6),
            textcoords="offset points", fontsize=6.5, color="#555555", ha="center", va="bottom")

ax.set_xlim(0.0, 30.0)
ax.set_ylim(2e3, 3e5)
ax.set_xlabel("Core power $P$ (W)")
ax.set_ylabel("Random bits per second, one MTJ")
ax.grid(True, which="major", color="#e5e5e5", lw=0.6)
ax.set_axisbelow(True)

# Top axis: the core temperature that each power gives, T = T_room + R_th P
top = ax.secondary_xaxis("top", functions=(lambda p: core_temperature(p) - 273.15,
                                            lambda t: (t + 273.15 - T_room) / R_th))
top.set_xlabel("Core temperature (°C)")

fig.tight_layout()
fig.savefig("bitrate.pdf")
fig.savefig("bitrate.png")
