print("------Bienvenido al derivador de polinomios------")
print("Nota: El ultimo monomio debe tener exponente 0")

Bases = []
Exponentes = []

while True:
    base = float(input("Ingrese la base del término: "))
    exponente = float(input("Ingrese el exponente del término : "))
    
    if exponente == 0:
        break
    
    Bases.append(base)
    Exponentes.append(exponente)


derivadas = []
for i in range(len(Bases)):
    coef = round(Bases[i] * Exponentes[i], 2)
    exp = Exponentes[i] - 1
    derivadas.append((coef, exp))


print("\nLa derivada del polinomio es:")
derivada_str = ""
for coef, exp in derivadas:
    if coef.is_integer():
        coef = int(coef)
    
    if exp == 0:
        derivada_str += f"{coef} + "
    elif exp == 1:
        derivada_str += f"{coef}x + "
    else:
        derivada_str += f"{coef}x^{exp} + "

print(derivada_str.rstrip(" + "))