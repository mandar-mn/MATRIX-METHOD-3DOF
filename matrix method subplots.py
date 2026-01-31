# final working code for 3 DOF problem
import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

m1 = sp.Float(input("m1 = "))
m2 = sp.Float(input("m2 = "))
m3 = sp.Float(input("m3 = "))

k1 = sp.Float(input("k1 = "))
k2 = sp.Float(input("k2 = "))
k3 = sp.Float(input("k3 = "))

M11 = m1; M12 = 0;  M13 = 0
M21 = 0;  M22 = m2; M23 = 0
M31 = 0;  M32 = 0;  M33 = m3

M = sp.Matrix([
    [M11, M12, M13],
    [M21, M22, M23],
    [M31, M32, M33]
])

K11 = k1 + k2
K12 = -k2
K13 = 0

K21 = -k2
K22 = k2 + k3
K23 = -k3

K31 = 0
K32 = -k3
K33 = k3

K = sp.Matrix([
    [K11, K12, K13],
    [K21, K22, K23],
    [K31, K32, K33]
])


Minv = M.inv()
D = Minv * K

l = sp.symbols('l')
I = sp.eye(3)

A = D - l*I
char_eq = A.det()
char_eq = sp.expand(char_eq)

print("\nCharacteristic equation:")
sp.pprint(char_eq)

eigenvalues = sp.solve(char_eq, l)

print("\nEigenvalues (ω²):")
sp.pprint(eigenvalues)

x1, x2, x3 = sp.symbols('x1 x2 x3')
X = sp.Matrix([x1, x2, x3])

modes = []
print("\nMode shapes (assuming x1 = 1):")

for i in range(len(eigenvalues)):
    lam = eigenvalues[i]
    B = D - lam*I
    eq_vector = B * X
    eq1 = eq_vector[0].subs(x1, 1)
    eq2 = eq_vector[1].subs(x1, 1)
    solution = sp.solve(
        [eq1, eq2],
        [x2, x3]
    )
    mode1 = 1
    mode2 = solution[x2]
    mode3 = solution[x3]

    mode = sp.Matrix([mode1, mode2, mode3])
    modes.append(mode)
    print(f"\nMode {i+1}:")
    sp.pprint(sp.simplify(mode))
dof = [1, 2, 3]



# ---------------- SUBPLOT MODE SHAPES ----------------

dof = [1, 2, 3]

plt.figure(figsize=(12, 4))

for i in range(len(modes)):

    phi = modes[i]

    y1 = float(phi[0])
    y2 = float(phi[1])
    y3 = float(phi[2])

    y = [y1, y2, y3]

    # Natural frequency from eigenvalue
    #omega = float(sp.sqrt(eigenvalues[i]))
    omega = float(sp.sqrt(eigenvalues[i]).evalf().as_real_imag()[0])


    plt.subplot(1, 3, i+1)
    plt.plot(dof, y, marker='o', linewidth=2)
    plt.axhline(0)
    plt.xlabel("Degree of Freedom")
    plt.ylabel("Mode shape amplitude")
    plt.title(f"Mode {i+1}\nω = {omega:.3f} rad/s")
    plt.grid(True)

plt.suptitle("Mode Shapes of 3-DOF System", fontsize=14, fontweight='bold')
plt.tight_layout()
plt.show()
