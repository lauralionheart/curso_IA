import sympy as sp

x = sp.Symbol('x')
f = x**2
integral_definida = sp.integrate(f, (x, 0, 2))
integral_indefinida = sp.integrate(f, x)

print("Integral definida: ", integral_definida)
print("Integral indefinida: ", integral_indefinida)