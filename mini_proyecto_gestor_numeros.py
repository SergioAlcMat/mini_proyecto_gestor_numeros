#Crearemos un programa que: 
#1- pida numeros al usuario.
#2- los guarde.
#3- Cuando el usuario escribe 0, el programa: muestra todos los numeros introducidos, dice cuantos numeros se introdujeron, dice cuantos son positivos y cuantos negativos.


numeros = []

solicitar = int(input("Añada un número: "))

while solicitar != 0:
    numeros.append(solicitar)
    solicitar = int(input("Añada un número: "))

for i in numeros:
    print(i)

positivos = 0
negativos = 0

for i in numeros:
    if i > 0:
        positivos = positivos + 1
    elif i < 0:
        negativos = negativos + 1

print(f"Cantidad total de números: {len(numeros)}")
print(f"Números positivos: {positivos}")
print(f"Números negativos: {negativos}")