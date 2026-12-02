# Documentação da Linguagem Cearês — Projetos 1 e 2

**Referência das gírias:** [Dicionário Cearês da ABIH-CE](https://www.abih-ce.com.br/dicionario-ceares)  
**Extensão dos arquivos:** `.ce`  
**Linguagem de destino:** Python 3 (`.py`)  

## 👥 Integrantes da Equipe
- Nome: PEDRO LEVI MOURA XIMENES - Matrícula: 592812
- Nome: KLAVIA MIRANDA RODRIGUES - Matrícula: 592814
- Nome: JAMESSON ALBERTO TOME FERREIRA - Matrícula: 596028
- Nome: GUSTAVO MENESES XAVIER ABREU CARDOSO - Matrícula: 596031
- Nome: THALISIA PEREIRA OLIVEIRA - Matrícula: 558447
- Nome: LAYNY VITORIA CARLOS DE MORAIS - Matrícula: 558448

---

## 1. Visão Geral
O **Cearês** é uma linguagem esotérica inspirada nas expressões típicas do Ceará, expandida no Projeto 2 com funções recursivas (**Mungangas**), listas dinâmicas (**Catrefas**), entrada do teclado (**Diabéisso**) e persistência nativa em JSON (**Bodega**).

- O programa começa com `EI MACHO, PRESTA ATENÇÃO!` e finaliza com `CABÔ-SE O QUE ERA DOCE!`.
- Atribuições de variáveis são feitas "no quengo" (cabeça).
- O laço de repetição é o **Arrodeio** (`ARRUDIE ENQUANTO ... :`).
- O bloco condicional usa `AÍ DENTO :` para o ramo alternativo (*else*) e fecha com `VÔTE`.
- As operações aritméticas usam gírias cearenses (`BOTAR PRA MOER`, `RANCAR EM`, `ESTRIBAR`).

---

## 2. Tipos de Dados Suportados

| Tipo Cearês | Tipo Python | Significado no Cearês | Exemplo |
| :--- | :--- | :--- | :--- |
| **`ESTRIBADO`** | `int` | Pessoa cheia do dinheiro (inteiro) | `99`, `7` |
| **`GASGUITO`** | `str` | Voz fina e estridente (texto) | `"Hello World!"` |
| **`CISMADO`** | `bool` | Desconfiado / em dúvida | `ARRETADO` (True), `ARIADO` (False) |
| **`CATREFA`** | `list` | Bando, monte de coisas (lista) | `[85, 24, 63]` |

---

## 3. Comandos e Regras da Linguagem

### 3.1. Comentários (Fuxico)
Comentários são considerados fuxicos (fofocas) e são ignorados pelo tradutor:
- `FUXICO: texto do comentário`

### 3.2. Declaração e Atribuição
- `EI MACHO <var> É UM CABRA <tipo> COM <valor>`
- `EI MACHO <var> É UM CABRA <tipo>` *(inicia vazio/zerado)*
- `BOTE <expressao> NO QUENGO DE <var>`

### 3.3. Operações Aritméticas e Expressões
- **Soma:** `BOTAR PRA MOER <var> COM <valor>`
- **Subtração:** `RANCAR EM <var> COM <valor>`
- **Multiplicação:** `ESTRIBAR <var> COM <valor>`
- **Operadores em expressões:** `MAIS` (`+`), `MENOS` (`-`), `VEZES` (`*`), `IGUAL A` (`==`), `DIFERENTE DE` (`!=`), `MAIOR QUE` (`>`), `MENOR QUE` (`<`), `MAIOR OU IGUAL A` (`>=`), `MENOR OU IGUAL A` (`<=`).

### 3.4. Entrada e Saída de Dados
- **Impressão:** `GAITAR <argumentos>`
- **Leitura de número:** `DIABÉISSO NUMERO <mensagem> GUARDADO NO QUENGO DE <var>`
- **Leitura de texto:** `DIABÉISSO <mensagem> GUARDADO NO QUENGO DE <var>`

### 3.5. Controle de Fluxo
- **Enquanto:** `ARRUDIE ENQUANTO <condicao> :` ... `ACABOU O ARRODEIO`
- **Condicional:** `SE <condicao> :` ... `AÍ DENTO :` ... `VÔTE`

### 3.6. Funções (Mungangas)
```ceares
MUNGANGA nome_da_funcao COM (param1, param2) :
    AVISE QUE variavel_global É GLOBAL
    DEVOLVA O TROCO valor_retorno
ACABOU A MUNGANGA

CHAMAR A MUNGANGA nome_da_funcao COM (arg1, arg2)
```

### 3.7. Listas (Catrefas) e Arquivos JSON (Bodega)
- Inserir no final: `BOTE NO FINAL DA CATREFA <lista> COM <item>`
- Remover por índice: `REMOVA DA CATREFA <lista> NA POSIÇÃO <indice>`
- Atualizar índice: `BOTE <valor> NA POSIÇÃO <indice> DA CATREFA <lista>`
- Ler índice em expressões: `ITEM <indice> DA CATREFA <lista>`
- Tamanho: `TAMANHO(<lista>)` ou `COMPRIMENTO(<lista>)`
- Salvar JSON: `GRAVAR JSON NA BODEGA <caminho_arquivo> COM <dados>`
- Carregar JSON: `LER JSON DA BODEGA <caminho_arquivo> GUARDADO NO QUENGO DE <var>`

---

## 4. Dicionário de Termos Usados

- **Fuxico:** Fofoca, conversa fiada (comentários).
- **Quengo:** Cabeça (memória das variáveis).
- **Arrudiar:** Dar a volta (laço while).
- **Aí dento!:** Desaforo/negação (ramo else).
- **Vôte:** Espanto (fim de if).
- **Gaitar:** Falar alto (print).
- **Diabéisso:** Pergunta / espanto ("que diabo é isso?", entrada via teclado).
- **Munganga:** Palhaçada, arte / função (sub-rotina).
- **Catrefa:** Bando, monte de coisas (lista).
- **Bodega:** Mercearia / depósito (armazenamento em arquivo JSON).
- **Rancar:** Arrancar, tirar (subtração).
- **Botar pra moer:** Aumentar, somar (adição).
- **Estribar:** Multiplicar, ficar estribado (multiplicação).
- **Cabô-se o que era doce:** Acabou-se o que era bom / chegou ao fim (fim de execução).

---

## 5. Programas do Projeto 2

| Questão | Arquivo Fonte | Descrição |
| :--- | :--- | :--- |
| **Q1** (1 ponto) | `programas/q1_fatorial.ce` | Fatorial de $N$ via teclado ($0 \le N \le 15$). |
| **Q2** (2 pontos) | `programas/q2_fibonacci.ce` | $N$-ésima posição de Fibonacci ($1 \le N \le 10$). |
| **Q3** (2 pontos) | `programas/q3_hanoi.ce` | Torre de Hanói para 6 discos (63 movimentos). |
| **Q4** (2 pontos) | `programas/q4_ordenacao.ce` | Leitura e ordenação de $N$ inteiros ($0 \le N < 100$). |
| **Q5** (3 pontos) | `programas/q5_crud_json.ce` | CRUD completo de lista de informações salvo em `bodega.json`. |

---

## 6. Como Executar os Programas

> **Nota (Linux/macOS):** Caso o comando `python` não exista no seu sistema operacional, substitua `python` por `python3` nos comandos abaixo (ex.: `python3 tradutor.py ...` ou `python3 testar.py`).

```bash
# Testar todos os programas (Projeto 1 e Projeto 2):
python testar.py

# Projeto 1:
python tradutor.py programas/ola_mundo.ce --run
python tradutor.py programas/99_garrafas.ce --run
python tradutor.py programas/tabuada.ce --run

# Projeto 2:
python tradutor.py programas/q1_fatorial.ce --run
python tradutor.py programas/q2_fibonacci.ce --run
python tradutor.py programas/q3_hanoi.ce --run
python tradutor.py programas/q4_ordenacao.ce --run
python tradutor.py programas/q5_crud_json.ce --run
```
