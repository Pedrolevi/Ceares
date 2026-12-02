import json, os

n: int = 0
n = int(input("Digite a posição N da sequência de Fibonacci (entre 1 e 10): "))
if n < 1 :
    print("Vôte! A posição tem que ser entre 1 e 10!")
else:
    if n > 10 :
        print("Arre-égua! O número N tem que ser no máximo 10!")
    else:
        if n == 1 :
            print("O valor na posição ", n, " é: 1")
        else:
            if n == 2 :
                print("O valor na posição ", n, " é: 1")
            else:
                a: int = 1
                b: int = 1
                atual: int = 0
                cont: int = 3
                while cont <= n :
                    atual = a + b
                    a = b
                    b = atual
                    cont += 1
                print("O valor na posição ", n, " é: ", atual)
