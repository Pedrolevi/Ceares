import json, os

n: int = 0
n = int(input("Digite um número natural N (menor ou igual a 15): "))
if n > 15 :
    print("Arre-égua! O número tem que ser menor ou igual a 15!")
else:
    if n < 0 :
        print("Vôte! Não existe fatorial de número negativo!")
    else:
        fat: int = 1
        i: int = 1
        while i <= n :
            fat *= i
            i += 1
        print("O fatorial de ", n, " é: ", fat)
