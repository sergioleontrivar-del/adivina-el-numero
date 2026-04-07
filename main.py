import random
cont=0
ale=random.randint(1,20)
while True:
    guess=int(input("dime cual seria el numero"))
    if guess<ale:
        print("el numero es mayor")
    elif guess>ale:
        print("el numero es menor")
    elif guess==ale:
        print("adivinaste")
        break
    cont+=1


print("la cantidad de intentos es",cont)
