print("=============================")
print("             MI CALCULADORA")
print("=============================")

while True:
    print("")
    print("¿Que opracion deseas realizar?")
    print("1. Sumar")
    print("2. Restar")
    print("3. Salir")
    print("-----------------------")

    opcion = input("Elige una opcion: ")
    if opcion == "1":
        num1 = input("Ingresa el primer numero: ")
        num1 = int(num1)
        num2 = input("Ingresa el segundo numero: ")
        num2 = int(num2)
        print("El resultado de la suma es:", num1 + num2)

    elif opcion == "2":
        num1 = input("Ingresa el primer numero: ")
        num1 = int(num1)
        num2 = input("Ingresa el segundo numero: ")
        num2 = int(num2)
        print("El resultado de la resta es:", num1 - num2)

    elif opcion == "3":
        print("¡Graias por usar la calculadora!")
        break

    else:      
        print("Opcion incorrecta. Intenta nuevamente.")



print("============ ")