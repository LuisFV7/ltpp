import random

solution=[]
i=0
while i<5:
    solution += [random.randint(1,10)]
    i += 1

print("Hola campeón. Vamos a jugar")
print("Déjame que piense ... hummm ... ya he elegido la lista de números")

triesInput = input("¿Cúantas jugadas máximas quieres? Si se te acaban ¡ganaré yo!: ")

tries=0

while(True):
    responseHuman = input("Adivínala: ")
 
    if responseHuman == "respuestas":
         print("La solución es... ", solution)
         continue

    intento = []
    number=""

    for char in responseHuman:
        if char.isdigit():
            number+=char
        elif number != "":
            intento += [int(number)]
            number=""

    if number != "":
        intento += [int(number)]

    tries+=1

    responseAI=[]

    for j in range(5):
        if intento[j] == solution[j]:
            responseAI.append(1)
        else:
            responseAI.append(0)

    if responseAI == [1, 1, 1, 1, 1]:
        print("Muy bien!!! Ganaste!!! Has usado", tries, " intentos")
        break

    if tries == int(triesInput):
        print("Mi respuesta es:", responseAI)
        print("Has superado el máximo de jugadas. Perdiste!")
        break

    print("Mi respuesta es:", responseAI)
