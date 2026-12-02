import json, os

print("=================================================")
print("=== SISTEMA DE BODEGA CEARENSE (CRUD EM JSON) ===")
print("=================================================")
registros: list = []
if os.path.exists("bodega.json"):
    with open("bodega.json", 'r', encoding='utf-8') as _f: registros = json.load(_f)
executando: bool = True
while executando == True :
    print("")
    print("--- MENU DA BODEGA ---")
    print("1. Cadastrar informação (Create)")
    print("2. Listar informações (Read)")
    print("3. Atualizar informação (Update)")
    print("4. Deletar informação (Delete)")
    print("5. Sair da Bodega")
    opcao: int = 0
    opcao = int(input("Escolha uma opção (1 a 5): "))
    if opcao == 1 :
        nova_info: str = ""
        nova_info = input("Digite a informação para cadastrar: ")
        registros.append(nova_info)
        with open("bodega.json", 'w', encoding='utf-8') as _f:
            json.dump(registros, _f, ensure_ascii=False, indent=2)
        print(">> [CREATE] Informação cadastrada e salva no arquivo 'bodega.json'!")
    if opcao == 2 :
        if os.path.exists("bodega.json"):
            with open("bodega.json", 'r', encoding='utf-8') as _f: registros = json.load(_f)
        qtd: int = len(registros)
        if qtd == 0 :
            print(">> [READ] A bodega tá vazia, macho! Nenhuma informação cadastrada.")
        else:
            print(">> [READ] Informações cadastradas no 'bodega.json':")
            idx: int = 0
            while idx < qtd :
                item_atual: str = registros[idx]
                print("   Item [", idx, "]: ", item_atual)
                idx += 1
    if opcao == 3 :
        if os.path.exists("bodega.json"):
            with open("bodega.json", 'r', encoding='utf-8') as _f: registros = json.load(_f)
        qtd_up: int = len(registros)
        if qtd_up == 0 :
            print(">> [UPDATE] A bodega tá vazia! Num tem nada pra atualizar.")
        else:
            pos_up: int = 0
            pos_up = int(input("Digite o índice do item para atualizar: "))
            if pos_up < 0 :
                print(">> [UPDATE] Índice inválido, macho!")
            else:
                if pos_up >= qtd_up :
                    print(">> [UPDATE] Esse índice não existe na bodega!")
                else:
                    info_atualizada: str = ""
                    info_atualizada = input("Digite a nova informação: ")
                    registros[pos_up] = info_atualizada
                    with open("bodega.json", 'w', encoding='utf-8') as _f:
                        json.dump(registros, _f, ensure_ascii=False, indent=2)
                    print(">> [UPDATE] Informação atualizada com sucesso no 'bodega.json'!")
    if opcao == 4 :
        if os.path.exists("bodega.json"):
            with open("bodega.json", 'r', encoding='utf-8') as _f: registros = json.load(_f)
        qtd_del: int = len(registros)
        if qtd_del == 0 :
            print(">> [DELETE] A bodega tá vazia! Num tem nada pra deletar.")
        else:
            pos_del: int = 0
            pos_del = int(input("Digite o índice do item para deletar: "))
            if pos_del < 0 :
                print(">> [DELETE] Índice inválido, macho!")
            else:
                if pos_del >= qtd_del :
                    print(">> [DELETE] Esse índice não existe na bodega!")
                else:
                    del registros[pos_del]
                    with open("bodega.json", 'w', encoding='utf-8') as _f:
                        json.dump(registros, _f, ensure_ascii=False, indent=2)
                    print(">> [DELETE] Informação rebolada no mato (deletada) com sucesso!")
    if opcao == 5 :
        executando = False
        print("Saindo da bodega... Até logo, cabra bom!")
