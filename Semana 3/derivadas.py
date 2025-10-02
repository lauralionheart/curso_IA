import sympy as sp

#Una derivada mide la tasa de cambio de una función respecto a una variable.


x = sp.Symbol('x') # variable simbolica, representa la x en las matematicas
f = x**2

derivative = sp.diff(f,x)

print("Derivative: ", derivative)


#derivada parcial mide como cambia una funcion respecto a una variable mientras se mantiene constante la otra variable
x, y = sp.symbols('x y')
f = x**2 + y**2
grad_x = sp.diff(f, x)
grad_y = sp.diff(f, y)

print("Derivadas parciales:", grad_x,grad_y)



