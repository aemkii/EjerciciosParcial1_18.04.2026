#Ejercicio No.1 - Examen Parcial 18.04.2026

precioArticulo = 0
membresia=""
subtotalArticulo = 0
totalPago = 0

precioArticulo = int(input(f"Bienvenido\n¿Cuál es el precio del videojuego que deseas comprar?:\n"))
if precioArticulo >= 500:
    print(f"Obtuviste un descuento del 10%")
    subtotalArticulo = precioArticulo * 0.90
    print(f"El subtotal a pagar es: {subtotalArticulo}")
else:
    subtotalArticulo = precioArticulo
    print(f"El subtotal a pagar es: {subtotalArticulo}")
    
membresia = input(f"¿Tienes una membresía VIP?:\n").strip().lower()
if membresia == "si":
    print("Felicitaciones, obtuviste un descuento del 15% sobre el subtotal de tu artículo")
    totalPago = subtotalArticulo * 0.85
    print(f"El total a pagar es: {totalPago}")
    print("Gracias por tu compra, vuelve pronto")
else:
    totalPago = subtotalArticulo
    print(f"El total a pagar es: {totalPago}")
    print("Gracias por tu compra, vuelve pronto")