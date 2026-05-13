import numpy as np
import matplotlib.pyplot as plt

lam = 3.9
l = 23.7
h = 16

theta_deg = np.linspace(0, 90, 3000)
theta = np.radians(theta_deg)

def F_B(theta):
    x = np.pi * l / lam * (1 - np.cos(theta))

    FB = np.ones_like(x)

    mask = np.abs(x) > 1e-10
    FB[mask] = np.sin(x[mask]) / x[mask]

    return FB


FB = np.abs(F_B(theta))
FB /= np.max(FB)

FE_single = FB * np.cos(theta)
FE_single /= np.max(FE_single)

FH_single = FB

FC = np.abs(np.cos(np.pi * h / lam * np.sin(theta)))
FC /= np.max(FC)

FH_double = FB * FC
FH_double /= np.max(FH_double)

FE_double = FH_double * np.cos(theta)
FE_double /= np.max(FE_double)


plt.figure(figsize=(12, 8))

plt.subplot(2, 2, 1)
plt.plot(theta_deg, FH_single, linewidth=2)
plt.axhline(0.707, linestyle='--')
plt.title("Однострижнева ДСА (H)")
plt.xlabel("θ, град")
plt.ylabel("F(θ)")
plt.grid()

plt.subplot(2, 2, 2)
plt.plot(theta_deg, FE_single, linewidth=2)
plt.axhline(0.707, linestyle='--')
plt.title("Однострижнева ДСА (E)")
plt.xlabel("θ, град")
plt.ylabel("F(θ)")
plt.grid()

plt.subplot(2, 2, 3)
plt.plot(theta_deg, FB, label='|F_B|')
plt.plot(theta_deg, FC, label='|F_C|')
plt.plot(theta_deg, FH_double, linewidth=2, label='|F_H|')

plt.axhline(0.707, linestyle='--')

plt.title("Двострижнева ДСА (H)")
plt.xlabel("θ, град")
plt.ylabel("F(θ)")
plt.legend()
plt.grid()

plt.subplot(2, 2, 4)
plt.plot(theta_deg, FE_double, linewidth=2)
plt.axhline(0.707, linestyle='--')

plt.title("Двострижнева ДСА (E)")
plt.xlabel("θ, град")
plt.ylabel("F(θ)")
plt.grid()

plt.tight_layout()
plt.show()