nombre = input("Ingrese su nombre: ")
cantidad = int(input("Ingrese la cantidad de productos a comprar: "))
totals = 0
contador = 1

while contador <= cantidad:
    precio = float(input(f"Ingrese el precio del producto {contador}: $"))
    totals += precio
    contador += 1

descuento = 0
if cantidad >= 5:

    bloques = cantidad // 5
    descuento = totals * (0.10 * bloques)

totalcd = totals - descuento

iva = totalcd * 0.15
totalf = totalcd + iva

print("\n------ FACTURA ------")
print(f"Comprador: {nombre}")
print(f"Subtotal: ${totals:.2f}")
print(f"Descuento: -${descuento:.2f}")
print(f"Subtotal con descuento: ${totalcd:.2f}")
print(f"IVA (15%): +${iva:.2f}")
print(f"Total: ${totalf:.2f}")