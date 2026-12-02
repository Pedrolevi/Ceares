import json, os

n: int = 0
n = int(input("Digite a quantidade N de valores (natural menor que 100): "))
if n < 0 :
    print("Vôte! N tem que ser um número natural (maior ou igual a 0)!")
else:
    if n >= 100 :
        print("Arre-égua! N tem que ser menor que 100!")
    else:
        lista: list = []
        k: int = 0
        while k < n :
            valor: int = 0
            valor = int(input("Digite um valor inteiro: "))
            lista.append(valor)
            k += 1
        print("=== ORDENAÇÃO DE LISTA (CATREFA) ===")
        print("Tamanho da lista N = ", n)
        print("Lista antes de ordenar: ", lista)
        i: int = 0
        while i < n :
            j: int = 0
            limite: int = n - i - 1
            while j < limite :
                proximo: int = j + 1
                val_atual: int = lista[j]
                val_prox: int = lista[proximo]
                if val_atual > val_prox :
                    lista[j] = val_prox
                    lista[proximo] = val_atual
                j += 1
            i += 1
        print("Lista depois de ordenada: ", lista)
