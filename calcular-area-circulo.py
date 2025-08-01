import math

#Paso 1 : Solicitar al usuario que ingrese el radio del círculo del que quiere calcular el área 
radio = float(input("Por favor, ingresá el radio del círculo:"))

#Paso 2 : Calcular el área del círculo utilizando la fórmular  área = π * radio^2
area = math.pi * (radio**2)

#Paso 3 : Mostrar al usuario el área calculada
print("El área del circulo con radio", radio, "es:", area)