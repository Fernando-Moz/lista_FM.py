numeros = [3, 8, 15, 22, 7, 10, 41, 6, 9, 30]

pares = []
impares = []

for n in numeros:
    if n % 2 == 0:
        pares.append(n)
    else:
        impares.append(n)

print("Lista original:", numeros)
print("Pares:", pares)
print("Impares:", impares)