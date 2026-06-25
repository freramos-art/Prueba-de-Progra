import random

#Solicitar dos números

print("Bienvenido al juego de azar, su función será definir el rango y posteriormente intentar acertar el número escondido")

Num1=int(input("Indique su primer número número: \n"))
Num2=int(input("Indique su primer número número: \n")) 

#Definir el número menor, independiente su orden de ingreso

if Num1>Num2:
    Num1,Num2=Num2,Num1

#Generar el número aleatorio dentro del rango

Aleatorio=random.randint(Num1,Num2)

#Múltiplo de 3 del número aleatorio

Aleatorio=(Aleatorio//3)*3

#Si queda fuera del rango, ocupar el limite inferior (el número menor)

if Aleatorio<Num1:
    Aleatorio=Num1

#Intento 1 + pistas


Intento1=int(input("Indica tu primer intento: \n"))

if Intento1>Aleatorio:
    print("El número debe ser menor")
elif Intento1<Aleatorio:
    print("El número debe ser mayor")
else:
    print("Felicitaciones: Ganaste🎊🎉🥳")
    exit()

#Intento 2 + pistas +qué intento estuvo más cerca

Intento2=int(input("Indica tu segundo intento: \n"))

if abs(Intento1-Aleatorio)>abs(Intento2-Aleatorio):
    print("El intento 2 estuvo más cercano que el intento 1")
elif abs(Intento1-Aleatorio)<abs(Intento2-Aleatorio):
    print("El intento 1 estuvo más cercano que el intento 2")

else:
    print("Ambos intentos estuvieron cercano")

print("")

if Intento2>Aleatorio:
    print("El número debe ser menor")
elif Intento2<Aleatorio:
    print("El número debe ser mayor")
else:
    print("Felicitaciones: Ganaste🎊🎉🥳")
    exit()

#Intento 3 (Final y mostrar el número)

Intento3=int(input("Indica tu tercer y último intento: \n"))

if Intento3==Aleatorio:
    print("Felicitaciones: Ganaste🎊🎉🥳")
else:
    print(f"Perdiste, el número era {Aleatorio}")