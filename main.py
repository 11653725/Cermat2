import sympy as sp
import math

# 1
hmotnost_za_600 = (600 / 150)
cena_drazsi = (hmotnost_za_600 / 0.5 * 120) * 0.65
print("(1) ", cena_drazsi, "Kč")

# 2
T, l, g = sp.symbols("T l g")
rovnice = sp.Eq(T, 2 * sp.pi * sp.sqrt(l / g))
print("(2) ", sp.solve(rovnice, l)[0])

# 3
delitele_1470 = [n for n in range(121, 320) if 1470 % n == 0]
print("(3) ", delitele_1470)

# 4
a = sp.symbols("a")
vyraz = (1 - 2*a)**2 / (((1 + 4*a**2) / (1 + 2*a)) - 2*a)
print("(4) ", sp.simplify(vyraz))

# 5
d, x = sp.symbols("d x")
bezne_palivo = (6.5 / 100) * d * 34.80
power_palivo = (5.8 / 100) * d * (34.80 + x)

print("(5) bezne-", sp.simplify(bezne_palivo))
print("(5.1) power-", sp.simplify(power_palivo))

# 6
reseni_x = sp.solve(sp.Eq(bezne_palivo, power_palivo), x)[0]
print("(6)", reseni_x, "Kč")

# 7
x_var, y_var, z_var = sp.symbols("x y z")
reseni_soustavy = sp.solve([
    sp.Eq(x_var + 2*y_var + z_var, 15),
    sp.Eq(x_var - 2*y_var + z_var, 3),
    sp.Eq(2*x_var + 3*z_var, 9)
], [x_var, y_var, z_var])

print("(7)", reseni_soustavy)

x = 4**5

# 10.1
vysledek_1 = (math.log(x, 4))**3

# 10.2
vysledek_2 = math.log(x**3, 4)

print("(10) x =", x)
print("(10.1)", vysledek_1)
print("(10.2)", vysledek_2)