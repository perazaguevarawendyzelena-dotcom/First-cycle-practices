monto = float(input("Ingresa el monto de la compra: "))

if monto > 100:
    descuento = monto * 0.20
    total = monto - descuento
    print("Descuento del 20% aplicado")
elif monto >= 50:
    descuento = monto * 0.10
    total = monto - descuento
    print("Descuento del 10% aplicado")
else:
    descuento = 0
    total = monto
    print("Sin descuento")

print("Total a pagar:", total)