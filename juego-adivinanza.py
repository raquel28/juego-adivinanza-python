import random 

numero_secreto = random.randint(0,99)
cant_intentos = 0
cant_max_intentos = 5
adivinado = False

print("¡Bienvenido al juego de adivinar!")

while not adivinado and cant_intentos < cant_max_intentos:
    if not cant_intentos < cant_max_intentos:
        print("GAME OVER")
        break
    
    numero = int(input("Introduce un número del 1 al 99 ") )

    if numero == numero_secreto:
        print("Felicidades has adivinado el numero secreto")
        adivinado = True

    elif numero < numero_secreto:
        print("El número es mayor al ingresado")

    else: 
        print ("El numero es menor al ingresado")

    cant_intentos += 1

if not cant_intentos < cant_max_intentos:
    print("GAME OVER")

 