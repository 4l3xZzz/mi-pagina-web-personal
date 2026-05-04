productos = [
    ["Teclado", 2, 45000],
    ["Monitor", 1, 120000],
    ["Mouse", 3, 20000]
]

total = 0

print("================================")
print("        TICKET DE COMPRA        ")
print("================================")

print("Producto        Cant   Precio   Subtotal")
print("----------------------------------------")

for producto in productos:
    nombre = producto[0]
    cantidad = producto[1]
    precio = producto[2]

    subtotal = cantidad * precio
    total = total + subtotal

    # calcular espacios (len funciona con números convertidos automáticamente en print)
    esp_nombre = 15 - len(nombre)
    esp_cant = 6 - len(cantidad.__format__(""))
    esp_precio = 8 - len(precio.__format__(""))
    esp_sub = 10 - len(subtotal.__format__(""))

    print(
        nombre, " " * esp_nombre,
        cantidad, " " * esp_cant,
        precio, " " * esp_precio,
        subtotal,
        sep=""
    )

print("----------------------------------------")

esp_total = 25 - len(total.__format__(""))

print("TOTAL:", " " * esp_total, total, sep="")
print("================================")