numeros = []
cantidad = int(input("¿Cuántos números quieres introducir? "))

for i in range(cantidad):
    numero = float(input(f"Número {i + 1}: "))
    numeros.append(numero)

print("De menor a mayor:", sorted(numeros))
print("De mayor a menor:", sorted(numeros, reverse=True))