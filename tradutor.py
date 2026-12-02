import os, re, json, argparse

TIPOS_CEARES = {
    "ESTRIBADO": ("int", "0"),
    "GASGUITO": ("str", '""'),
    "CISMADO": ("bool", "False"),
    "CATREFA": ("list", "[]"),
}

def inferir_tipo_expr(expr, tipos_vars):
    e = expr.strip()
    if re.fullmatch(r'"[^"]*"|\'[^\']*\'', e): return "GASGUITO"
    if e in ("True", "False") or re.search(r'==|!=|<|>', e): return "CISMADO"
    if e.startswith("["): return "CATREFA"
    if re.fullmatch(r'-?\d+|len\(.*\)', e): return "ESTRIBADO"
    if re.fullmatch(r'[a-zA-Z_]\w*', e): return tipos_vars.get(e)
    partes = [p for p in re.split(r'\s*[-+*]\s*', e) if p]
    if len(partes) < 2: return None
    tipos = {inferir_tipo_expr(p, tipos_vars) for p in partes}
    return tipos.pop() if len(tipos) == 1 else None

def validar_tipo(tipo_raw, num):
    tipo = tipo_raw.upper()
    if tipo not in TIPOS_CEARES:
        raise SyntaxError(f"Linha {num}: Tipo desconhecido '{tipo_raw}'. Use: {', '.join(TIPOS_CEARES)}")
    return tipo

def exigir_tipo(num, var, esperado, tipos_vars):
    if var in tipos_vars and tipos_vars[var] != esperado:
        raise TypeError(f"Linha {num}: '{var}' é {tipos_vars[var]}, esperado {esperado}")

def verificar_compatibilidade(num, var, esperado, expr_py, tipos_vars):
    tipo_expr = inferir_tipo_expr(expr_py, tipos_vars)
    if tipo_expr and tipo_expr != esperado:
        raise TypeError(f"Linha {num}: '{var}' é {esperado}, mas recebeu {tipo_expr}")

def traduzir_expressao(expr):
    subst = [
        (r'\bITEM\s+(.+?)\s+DA\s+CATREFA\s+([a-zA-Z_]\w*)\b', r'\2[\1]'),
        (r'\bARRETADO\b', 'True'), (r'\bARIADO\b', 'False'),
        (r'\bMAIS\b', '+'), (r'\bMENOS\b', '-'), (r'\bVEZES\b', '*'),
        (r'\bMAIOR OU IGUAL A\b', '>='), (r'\bMENOR OU IGUAL A\b', '<='),
        (r'\bIGUAL A\b', '=='), (r'\bDIFERENTE DE\b', '!='),
        (r'\bMAIOR QUE\b', '>'), (r'\bMENOR QUE\b', '<'),
        (r'\bCOMPRIMENTO\(', 'len('), (r'\bTAMANHO\(', 'len('),
    ]
    resultado = []
    for p in re.split(r'("[^"]*"|\'[^\']*\')', expr):
        if not p.startswith(('"', "'")):
            for padrao, troca in subst:
                p = re.sub(padrao, troca, p, flags=re.IGNORECASE)
        resultado.append(p)
    return "".join(resultado)

def traduzir(codigo_fonte):
    codigo_py, indent, iniciou, finalizou, tipos_vars = ["import json, os", ""], 0, False, False, {}
    for num, raw in enumerate(codigo_fonte.splitlines(), 1):
        linha = raw.strip()
        if not linha or linha.upper().startswith("FUXICO:"):
            continue
        if not iniciou:
            if re.match(r'^EI\s+MACHO\s*,?\s*PRESTA\s+ATEN[CÇ][AÃ]O\s*!?$', linha, re.IGNORECASE):
                iniciou = True
                continue
            raise SyntaxError(f"Linha {num}: Deve iniciar com 'EI MACHO, PRESTA ATENÇÃO!'")
        if re.match(r'^CAB[OÔ]-SE\s+O\s+QUE\s+ERA\s+DOCE\s*!?$', linha, re.IGNORECASE):
            finalizou = True
            break
        if m := re.match(r'^MUNGANGA\s+([a-zA-Z_]\w*)\s+COM\s*\((.*?)\)\s*:$', linha, re.IGNORECASE):
            codigo_py.append("    " * indent + f"def {m.group(1)}({m.group(2)}):")
            indent += 1
        elif any(re.match(p, linha, re.IGNORECASE) for p in (r'^ACABOU\s+A\s+MUNGANGA$', r'^ACABOU\s+O\s+ARRODEIO$', r'^V[OÔ]TE\s*!?$')):
            if indent == 0:
                raise SyntaxError(f"Linha {num}: Fechamento de bloco inválido '{linha}'")
            indent -= 1
        elif m := re.match(r'^DEVOLVA\s+O\s+TROCO\s+(.+)$', linha, re.IGNORECASE):
            codigo_py.append("    " * indent + f"return {traduzir_expressao(m.group(1))}")
        elif m := re.match(r'^AVISE\s+QUE\s+([a-zA-Z_]\w*)\s+[EÉ]\s+GLOBAL$', linha, re.IGNORECASE):
            codigo_py.append("    " * indent + f"global {m.group(1)}")
        elif m := re.match(r'^CHAMAR\s+A\s+MUNGANGA\s+([a-zA-Z_]\w*)\s+COM\s+\((.*)\)$', linha, re.IGNORECASE):
            codigo_py.append("    " * indent + f"{m.group(1)}({traduzir_expressao(m.group(2))})")
        elif m := re.match(r'^CHAMAR\s+A\s+MUNGANGA\s+([a-zA-Z_]\w*\s*\(.*\))$', linha, re.IGNORECASE):
            codigo_py.append("    " * indent + traduzir_expressao(m.group(1)))
        elif m := re.match(r'^DIAB[EÉ]ISSO\s+NUMERO\s+(.+)\s+GUARDADO\s+NO\s+QUENGO\s+DE\s+([a-zA-Z_]\w*)$', linha, re.IGNORECASE):
            exigir_tipo(num, m.group(2), "ESTRIBADO", tipos_vars)
            codigo_py.append("    " * indent + f"{m.group(2)} = int(input({traduzir_expressao(m.group(1))}))")
        elif m := re.match(r'^DIAB[EÉ]ISSO\s+(.+)\s+GUARDADO\s+NO\s+QUENGO\s+DE\s+([a-zA-Z_]\w*)$', linha, re.IGNORECASE):
            exigir_tipo(num, m.group(2), "GASGUITO", tipos_vars)
            codigo_py.append("    " * indent + f"{m.group(2)} = input({traduzir_expressao(m.group(1))})")
        elif m := re.match(r'^BOTE\s+NO\s+FINAL\s+DA\s+CATREFA\s+([a-zA-Z_]\w*)\s+COM\s+(.+)$', linha, re.IGNORECASE):
            exigir_tipo(num, m.group(1), "CATREFA", tipos_vars)
            codigo_py.append("    " * indent + f"{m.group(1)}.append({traduzir_expressao(m.group(2))})")
        elif m := re.match(r'^REMOVA\s+DA\s+CATREFA\s+([a-zA-Z_]\w*)\s+NA\s+POSI[CÇ][AÃ]O\s+(.+)$', linha, re.IGNORECASE):
            exigir_tipo(num, m.group(1), "CATREFA", tipos_vars)
            codigo_py.append("    " * indent + f"del {m.group(1)}[{traduzir_expressao(m.group(2))}]")
        elif m := re.match(r'^BOTE\s+(.+)\s+NA\s+POSI[CÇ][AÃ]O\s+(.+)\s+DA\s+CATREFA\s+([a-zA-Z_]\w*)$', linha, re.IGNORECASE):
            exigir_tipo(num, m.group(3), "CATREFA", tipos_vars)
            codigo_py.append("    " * indent + f"{m.group(3)}[{traduzir_expressao(m.group(2))}] = {traduzir_expressao(m.group(1))}")
        elif m := re.match(r'^GRAVAR\s+JSON\s+NA\s+BODEGA\s+(.+)\s+COM\s+(.+)$', linha, re.IGNORECASE):
            codigo_py.append("    " * indent + f"with open({traduzir_expressao(m.group(1))}, 'w', encoding='utf-8') as _f:")
            codigo_py.append("    " * (indent + 1) + f"json.dump({traduzir_expressao(m.group(2))}, _f, ensure_ascii=False, indent=2)")
        elif m := re.match(r'^LER\s+JSON\s+DA\s+BODEGA\s+(.+)\s+GUARDADO\s+NO\s+QUENGO\s+DE\s+([a-zA-Z_]\w*)$', linha, re.IGNORECASE):
            c = traduzir_expressao(m.group(1))
            codigo_py.append("    " * indent + f"if os.path.exists({c}):")
            codigo_py.append("    " * (indent + 1) + f"with open({c}, 'r', encoding='utf-8') as _f: {m.group(2)} = json.load(_f)")
        elif m := re.match(r'^EI\s+MACHO\s+([a-zA-Z_]\w*)\s+[EÉ]\s+UM\s+CABRA\s+([a-zA-Z_]\w*)\s+COM\s+(.+)$', linha, re.IGNORECASE):
            var, tipo = m.group(1), validar_tipo(m.group(2), num)
            expr_py = traduzir_expressao(m.group(3))
            verificar_compatibilidade(num, var, tipo, expr_py, tipos_vars)
            tipos_vars[var] = tipo
            codigo_py.append("    " * indent + f"{var}: {TIPOS_CEARES[tipo][0]} = {expr_py}")
        elif m := re.match(r'^EI\s+MACHO\s+([a-zA-Z_]\w*)\s+[EÉ]\s+UM\s+CABRA\s+([a-zA-Z_]\w*)$', linha, re.IGNORECASE):
            var, tipo = m.group(1), validar_tipo(m.group(2), num)
            tipos_vars[var] = tipo
            py_tipo, v_pad = TIPOS_CEARES[tipo]
            codigo_py.append("    " * indent + f"{var}: {py_tipo} = {v_pad}")
        elif m := re.match(r'^BOTE\s+(.+)\s+NO\s+QUENGO\s+DE\s+([a-zA-Z_]\w*)$', linha, re.IGNORECASE):
            var, expr_py = m.group(2), traduzir_expressao(m.group(1))
            if var in tipos_vars:
                verificar_compatibilidade(num, var, tipos_vars[var], expr_py, tipos_vars)
            codigo_py.append("    " * indent + f"{var} = {expr_py}")
        elif m := re.match(r'^GAITAR(?:\s+(.+))?$', linha, re.IGNORECASE):
            codigo_py.append("    " * indent + f"print({traduzir_expressao(m.group(1) or '')})")
        elif m := re.match(r'^ARRUDIE\s+ENQUANTO\s+(.+)\s*:$', linha, re.IGNORECASE):
            codigo_py.append("    " * indent + f"while {traduzir_expressao(m.group(1))}:")
            indent += 1
        elif m := re.match(r'^SE\s+(.+)\s*:$', linha, re.IGNORECASE):
            codigo_py.append("    " * indent + f"if {traduzir_expressao(m.group(1))}:")
            indent += 1
        elif re.match(r'^A[IÍ]\s+DENTO\s*:$', linha, re.IGNORECASE):
            if indent == 0:
                raise SyntaxError(f"Linha {num}: 'AÍ DENTO :' sem bloco 'SE' aberto")
            indent -= 1
            codigo_py.append("    " * indent + "else:")
            indent += 1
        else:
            for padrao, op in ((r'^BOTAR\s+PRA\s+MOER\s+([a-zA-Z_]\w*)\s+COM\s+(.+)$', '+='), (r'^RANCAR\s+EM\s+([a-zA-Z_]\w*)\s+COM\s+(.+)$', '-='), (r'^ESTRIBAR\s+([a-zA-Z_]\w*)\s+COM\s+(.+)$', '*=')):
                if m := re.match(padrao, linha, re.IGNORECASE):
                    var, expr_py = m.group(1), traduzir_expressao(m.group(2))
                    if var in tipos_vars:
                        if tipos_vars[var] != "ESTRIBADO" and not (op == "+=" and tipos_vars[var] == "GASGUITO"):
                            raise TypeError(f"Linha {num}: Operação '{op}' inválida para '{var}' ({tipos_vars[var]})")
                        verificar_compatibilidade(num, var, tipos_vars[var], expr_py, tipos_vars)
                    codigo_py.append("    " * indent + f"{var} {op} {expr_py}")
                    break
            else:
                raise SyntaxError(f"Linha {num}: Comando não reconhecido: '{linha}'")
    if not iniciou: raise SyntaxError("Faltou o cabeçalho 'EI MACHO, PRESTA ATENÇÃO!'")
    if not finalizou: raise SyntaxError("Faltou o encerramento 'CABÔ-SE O QUE ERA DOCE!'")
    if indent != 0: raise SyntaxError("Bloco não fechado antes de 'CABÔ-SE O QUE ERA DOCE!'")
    return "\n".join(codigo_py) + "\n"

def main():
    parser = argparse.ArgumentParser(description="Tradutor Cearês (.ce -> .py)")
    parser.add_argument("arquivo", help="Arquivo fonte .ce")
    parser.add_argument("-o", "--saida", help="Arquivo de saída .py", default=None)
    parser.add_argument("-r", "--run", action="store_true", help="Executa o código após a tradução")
    args = parser.parse_args()
    arq_py = args.saida or os.path.join("exemplos_gerados", os.path.basename(os.path.splitext(args.arquivo)[0]) + ".py")
    os.makedirs(os.path.dirname(arq_py) or ".", exist_ok=True)
    with open(args.arquivo, "r", encoding="utf-8") as f:
        codigo_gerado = traduzir(f.read())
    with open(arq_py, "w", encoding="utf-8") as f:
        f.write(codigo_gerado)
    print(f"Traduzido com sucesso: {args.arquivo} -> {arq_py}")
    if args.run:
        print(f"\n--- Executando {arq_py} ---")
        exec(codigo_gerado, {"__name__": "__main__"})

if __name__ == "__main__":
    main()
