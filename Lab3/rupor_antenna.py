import numpy as np
import matplotlib.pyplot as plt
import math

lambd = 3.1 / 100
a = 11 / 100
b = 11 / 100

theta_deg = []
FH = []
FE = []

for theta in np.arange(0.0001, np.pi / 2, 0.0001):

    fh = abs(
        ((1 + np.cos(theta)) / 2) *
        (np.sin(np.pi * a * np.sin(theta) / lambd) /
         (np.pi * a * np.sin(theta) / lambd))
    )

    fe = abs(
        ((1 + np.cos(theta)) / 2) *
        (np.sin(np.pi * b * np.sin(theta) / lambd) /
         (np.pi * b * np.sin(theta) / lambd))
    )

    FH.append(fh)
    FE.append(fe)
    theta_deg.append(math.degrees(theta))

HPBW_H = 0
HPBW_E = 0

for i in range(len(FH)):
    if FH[i] <= 0.707:
        HPBW_H = 2 * theta_deg[i]
        break

for i in range(len(FE)):
    if FE[i] <= 0.707:
        HPBW_E = 2 * theta_deg[i]
        break

side_lobes_H = []
side_lobes_E = []

for i in range(1, len(FH)-1):
    if FH[i] > FH[i-1] and FH[i] > FH[i+1]:
        side_lobes_H.append(FH[i])

for i in range(1, len(FE)-1):
    if FE[i] > FE[i-1] and FE[i] > FE[i+1]:
        side_lobes_E.append(FE[i])

max_side_H = max(side_lobes_H[1:])
max_side_E = max(side_lobes_E[1:])

print("Ширина головної пелюстки H:", round(HPBW_H, 2), "град")
print("Ширина головної пелюстки E:", round(HPBW_E, 2), "град")

print("Рівень найбільшої бокової пелюстки H:",
      round(max_side_H, 3))

print("Рівень найбільшої бокової пелюстки E:",
      round(max_side_E, 3))

plt.figure(figsize=(10, 5))

plt.plot(theta_deg, FH, label='H-plane')
plt.plot(theta_deg, FE, label='E-plane')

plt.axhline(0.707, linestyle='--', label='0.707 level')

plt.xlabel('Кут θ, градуси')
plt.ylabel('Нормована ДС')
plt.title('Діаграма спрямованості пірамідальної рупорної антени')

plt.grid(True)
plt.legend()

plt.show()