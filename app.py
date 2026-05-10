ventas_totales = 0
contador_ventas = 0
contador_vip = 0
contador_regular = 0
acum_vip = 0
acum_regular = 0
ventas_mayor_400 = 0
monto = float(input("Ingrese el monto de la venta (negativo para terminar): "))

while monto < 0:
    monto = float(input("Ingrese el monto de la venta (negativo para terminar): "))

    tipo = int(input("Tipo de cliente (1 = Regular, 2 = VIP): "))

    descuento = 0

    if tipo == 2:   # VIP
        contador_vip = contador_vip + 1

        if monto > 500:
            descuento = monto * 0.20
        else:
            descuento = monto * 0.10

        acum_vip = acum_vip + monto

    if tipo == 1:   # Regular
        contador_regular = contador_regular + 1

        if monto > 300:
            descuento = monto * 0.05
        else:
            descuento = 0

        acum_regular = acum_regular + monto

    total = monto - descuento

    if total > 400:
        ventas_mayor_400 = ventas_mayor_400 + 1

    ventas_totales = ventas_totales + total
    contador_ventas = contador_ventas + 1

    monto = float(input("Ingrese el monto de la venta (negativo para terminar): "))

if contador_ventas > 0:
    promedio = ventas_totales / contador_ventas
else:
    promedio = 0

tipo_mayor = "Igual cantidad"

if contador_vip > contador_regular:
    tipo_mayor = "VIP"

if contador_regular > contador_vip:
    tipo_mayor = "Regular"


print("Total vendido:", ventas_totales)
print("Promedio de ventas:", promedio)
print("Tipo de cliente que compró más:", tipo_mayor)
print("Ventas que superaron 400:", ventas_mayor_400)
