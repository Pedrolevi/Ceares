import json, os

total_movimentos: int = 0
def resolver_hanoi(discos, origem, destino, auxiliar):
    global total_movimentos
    if discos == 1 :
        print("Mover disco 1 da Torre ", origem, " para a Torre ", destino)
        total_movimentos += 1
    else:
        d_menos: int = discos - 1
        resolver_hanoi(d_menos, origem, auxiliar, destino)
        print("Mover disco ", discos, " da Torre ", origem, " para a Torre ", destino)
        total_movimentos += 1
        resolver_hanoi(d_menos, auxiliar, destino, origem)
print("=== RESOLVENDO TORRE DE HANOI (6 DISCOS) ===")
resolver_hanoi(6, "A", "C", "B")
print("")
print("Total de movimentos realizados: ", total_movimentos)
