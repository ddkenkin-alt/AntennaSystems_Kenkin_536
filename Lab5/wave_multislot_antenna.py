import numpy as np
import matplotlib.pyplot as plt

lam = 2.6
N = 14
d = 2.0
slot_length = 1.6

v = 1

lambda_v = 4.0

k = 2 * np.pi / lam

theta_deg = np.linspace(-90, 90, 4000)
theta = np.radians(theta_deg)

x1 = (np.pi * slot_length / lam) * np.sin(theta)

F1H = np.ones_like(theta)

mask1 = np.abs(x1) > 1e-12
F1H[mask1] = np.sin(x1[mask1]) / x1[mask1]

F1H = np.abs(F1H)

F1H = F1H / np.max(F1H)

psi = k * d * np.sin(theta) - (2 * np.pi / lambda_v) * d + v * np.pi

num = np.sin(N * psi / 2)
den = N * np.sin(psi / 2)

FHC = np.ones_like(theta)

mask2 = np.abs(den) > 1e-12
FHC[mask2] = num[mask2] / den[mask2]

FHC = np.abs(FHC)

FHC = FHC / np.max(FHC)

FH = F1H * FHC

FH = FH / np.max(FH)

half_power = 0.707

indices = np.where(FH >= half_power)[0]

theta_left = theta_deg[indices[0]]
theta_right = theta_deg[indices[-1]]

beamwidth = theta_right - theta_left

print("===================================")
print("Ширина головної пелюстки:")
print(f"{beamwidth:.2f} градусів")
print("===================================")

outside = np.where(
    (theta_deg < theta_left) |
    (theta_deg > theta_right)
)[0]

side_lobe = np.max(FH[outside])

print("Максимальний рівень бокових пелюсток:")
print(f"{side_lobe:.3f}")
print(f"{20*np.log10(side_lobe):.2f} dB")

plt.figure(figsize=(12, 7))

plt.plot(theta_deg, F1H, label='F1H(θ)')
plt.plot(theta_deg, FHC, label='FHC(θ)')
plt.plot(theta_deg, FH, linewidth=2, label='F_H(θ) = F1H * FHC')

plt.axhline(
    y=half_power,
    linestyle='--',
    label='Рівень 0.707'
)

plt.axvline(theta_left, linestyle=':')
plt.axvline(theta_right, linestyle=':')

plt.title('Нормована діаграма спрямованості ХЩА')
plt.xlabel('Кут θ (градуси)')
plt.ylabel('Нормована амплітуда')

plt.xlim(0, 90)
plt.ylim(0, 1.1)

plt.grid(True)
plt.legend()

plt.show()

print("\nНулі ДС:")

for m in range(-10, 11):

    arg = (lam * m) / (d * N) + lam / lambda_v - (v * lam) / (2 * d)

    if -1 <= arg <= 1:
        theta0 = np.degrees(np.arcsin(arg))
        print(f"m = {m:2d} -> θ0 = {theta0:.2f}°")

print("\nМаксимуми бокових пелюсток:")

for n in range(-10, 11):

    arg = ((2*n + 1) * lam) / (2 * d * N) + lam / lambda_v - (v * lam) / (2 * d)

    if -1 <= arg <= 1:

        theta_max = np.degrees(np.arcsin(arg))

        side = 1 / (N * np.sin(((2*n + 1) * np.pi) / (2 * N)))

        print(
            f"n = {n:2d} -> "
            f"θmax = {theta_max:.2f}°, "
            f"F = {abs(side):.3f}"
        )