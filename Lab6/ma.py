import numpy as np
import matplotlib.pyplot as plt
from scipy.special import jv

lam = 0.026
D = 0.5
f = 0.2

k = 2 * np.pi / lam

theta_deg = np.linspace(0, 40, 4000)
theta = np.radians(theta_deg)

u = (k * D / 2) * np.sin(theta)
v = 1.5

def safe_div(a, b):
    eps = 1e-12
    return a / np.where(np.abs(b) < eps, eps, b)

J0_u = jv(0, u)
J1_u = jv(1, u)
J2_u = jv(2, u)

J0_v = jv(0, v)
J1_v = jv(1, v)
J2_v = jv(2, v)

term1_H = 0.74 * safe_div(v * J1_v * J0_u - u * J1_u * J0_v, (v**2 - u**2))
term2_H = 0.26 * safe_div(J1_u, u)
term3_H = -0.25 * safe_div(u * J1_u * J2_v - v * J1_v * J2_u, (v**2 - u**2))

norm = 1 / (0.74 * (J1_v / v) + 0.13)

FH = (np.cos(theta / 2) ** 2) * (term1_H + term2_H + term3_H) * norm

term1_E = 0.74 * safe_div(v * J1_v * J0_u - u * J1_u * J0_v, (v**2 - u**2))
term2_E = 0.26 * safe_div(J1_u, u)
term3_E = 0.25 * safe_div(u * J1_u * J2_v - v * J1_v * J2_u, (v**2 - u**2))

FE = (np.cos(theta / 2) ** 2) * (term1_E + term2_E + term3_E) * norm

FH = np.abs(FH)
FE = np.abs(FE)

FH = FH / np.max(FH)
FE = FE / np.max(FE)

level = 0.707

def beamwidth(theta_deg, F):
    idx = np.where(F >= level)[0]
    left = theta_deg[idx[0]]
    right = theta_deg[idx[-1]]
    return right - left, left, right

bw_H, left_H, right_H = beamwidth(theta_deg, FH)
bw_E, left_E, right_E = beamwidth(theta_deg, FE)

print(f"Ширина головної пелюстки H-площини: {bw_H:.2f}°")
print(f"Межі: {left_H:.2f}° ... {right_H:.2f}°")

print(f"Ширина головної пелюстки E-площини: {bw_E:.2f}°")
print(f"Межі: {left_E:.2f}° ... {right_E:.2f}°")

plt.figure(figsize=(10, 5))
plt.plot(theta_deg, FH)
plt.axhline(level, linestyle='--')
plt.xlabel('θ, градуси')
plt.ylabel('Нормована ДС')
plt.title('Діаграма спрямованості ДзА (H-площина)')
plt.grid(True)

plt.axvline(left_H, linestyle=':')
plt.axvline(right_H, linestyle=':')

plt.show()

plt.figure(figsize=(10, 5))
plt.plot(theta_deg, FE)
plt.axhline(level, linestyle='--')
plt.xlabel('θ, градуси')
plt.ylabel('Нормована ДС')
plt.title('Діаграма спрямованості ДзА (E-площина)')
plt.grid(True)

plt.axvline(left_E, linestyle=':')
plt.axvline(right_E, linestyle=':')

plt.show()