# Cearês — Projetos 1 e 2

Linguagem esotérica baseada no [Dicionário Cearês da ABIH-CE](https://www.abih-ce.com.br/dicionario-ceares).

## 👥 Integrantes da Equipe
- Nome: PEDRO LEVI MOURA XIMENES - Matrícula: 592812
- Nome: KLAVIA MIRANDA RODRIGUES - Matrícula: 592814
- Nome: JAMESSON ALBERTO TOME FERREIRA - Matrícula: 596028
- Nome: GUSTAVO MENESES XAVIER ABREU CARDOSO - Matrícula: 596031
- Nome: THALISIA PEREIRA OLIVEIRA - Matrícula: 558447
- Nome: LAYNY VITORIA CARLOS DE MORAIS - Matrícula: 558448

## Arquivos do Projeto
- `tradutor.py`: Tradutor de código `.ce` para Python `.py`, organizado como um compilador (análise sintática, tabela de símbolos para tipos, pilha de blocos e geração de código).
- `DOCUMENTACAO.md`: Documentação das regras, tipos, comandos e questões.
- `testar.py`: Script para testar todos os programas automaticamente.
- `programas/`:
  - Projeto 1: `ola_mundo.ce`, `99_garrafas.ce`, `tabuada.ce`
  - Projeto 2:
    - `q1_fatorial.ce`: Questão 1 - Fatorial de N via teclado ($N \le 15$)
    - `q2_fibonacci.ce`: Questão 2 - N-ésima posição de Fibonacci ($1 \le N \le 10$)
    - `q3_hanoi.ce`: Questão 3 - Torre de Hanói com 6 discos (63 movimentos)
    - `q4_ordenacao.ce`: Questão 4 - Ordenação de lista com N inteiros ($N < 100$)
    - `q5_crud_json.ce`: Questão 5 - Sistema CRUD com persistência em JSON
- `exemplos_gerados/`: Arquivos Python gerados após a tradução.

## Como Executar

> **Nota (Linux/macOS):** Caso o comando `python` não exista no seu sistema operacional, substitua `python` por `python3` nos comandos abaixo (ex.: `python3 testar.py` ou `python3 tradutor.py ...`).

```bash
# Testar todos os programas de uma vez:
python testar.py

# Ou executar os programas do Projeto 1 individualmente:
python tradutor.py programas/ola_mundo.ce --run
python tradutor.py programas/99_garrafas.ce --run
python tradutor.py programas/tabuada.ce --run

# Ou executar os programas do Projeto 2 individualmente:
python tradutor.py programas/q1_fatorial.ce --run
python tradutor.py programas/q2_fibonacci.ce --run
python tradutor.py programas/q3_hanoi.ce --run
python tradutor.py programas/q4_ordenacao.ce --run
python tradutor.py programas/q5_crud_json.ce --run
```
