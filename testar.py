import subprocess, sys, os

pasta_projeto = os.path.dirname(os.path.abspath(__file__))
env_utf8 = {**os.environ, "PYTHONIOENCODING": "utf-8"}
caminho_bodega = os.path.join(pasta_projeto, "bodega.json")
bodega_anterior = open(caminho_bodega, "r", encoding="utf-8").read() if os.path.exists(caminho_bodega) else None

testes = [
    ("programas/ola_mundo.ce", None, ["Hello World!"]),
    ("programas/99_garrafas.ce", None, ["garrafa de cerveja"]),
    ("programas/tabuada.ce", None, ["7  x  10  =  70"]),
    ("programas/q1_fatorial.ce", "5\n", ["120"]),
    ("programas/q2_fibonacci.ce", "6\n", ["8"]),
    ("programas/q3_hanoi.ce", None, ["Mover disco  6  da Torre  A  para a Torre  C", "Total de movimentos realizados:  63"]),
    ("programas/q4_ordenacao.ce", "5\n50\n10\n40\n20\n30\n", ["[10, 20, 30, 40, 50]"]),
    ("programas/q5_crud_json.ce", "1\nRapadura\n2\n3\n0\nRapadura Preta\n2\n4\n0\n2\n5\n", ["[CREATE]", "Rapadura", "[UPDATE]", "Rapadura Preta", "[DELETE]", "A bodega tá vazia", "Saindo da bodega"]),
]

print("=== TESTANDO PROGRAMAS DO CEARÊS (PROJETO 1 E 2) ===")
todos_ok = True
try:
    if os.path.exists(caminho_bodega):
        os.remove(caminho_bodega)
    for prog, entrada, esperados in testes:
        res = subprocess.run([sys.executable, "tradutor.py", prog, "--run"], input=entrada, text=True, encoding="utf-8", capture_output=True, cwd=pasta_projeto, env=env_utf8)
        if res.returncode == 0 and all(esp in res.stdout for esp in esperados):
            print(f"  [OK] {prog}")
        else:
            print(f"  [ERRO] {prog}: {res.stderr or res.stdout}")
            todos_ok = False
finally:
    if bodega_anterior is not None:
        with open(caminho_bodega, "w", encoding="utf-8") as f:
            f.write(bodega_anterior)
    elif os.path.exists(caminho_bodega):
        os.remove(caminho_bodega)

if todos_ok:
    print("\nTODOS OS PROGRAMAS PASSARAM COM SUCESSO!")
else:
    print("\nHouve falhas em alguns programas.")
    sys.exit(1)
