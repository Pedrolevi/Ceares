# Documentação da Linguagem Cearês — Projetos 1 e 2

**Referência das gírias:** [Dicionário Cearês da ABIH-CE](https://www.abih-ce.com.br/dicionario-ceares)  
**Extensão dos arquivos:** `.ce`  
**Linguagem de destino:** Python 3 (`.py`)  
**Propósito:** Geral (Turing-completa: variáveis, condicionais, laços, funções recursivas, listas, entrada/saída e arquivos)  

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
- `EI MACHO <var> É UM CABRA <tipo>` *(inicia com o valor padrão do tipo: `0`, `""`, `ARIADO` ou `[]`)*
- `BOTE <expressao> NO QUENGO DE <var>` *(guarda um novo valor "no quengo" da variável já declarada)*

Exemplos:
```ceares
EI MACHO idade É UM CABRA ESTRIBADO COM 20
EI MACHO nome É UM CABRA GASGUITO COM "Chico"
EI MACHO ligado É UM CABRA CISMADO COM ARRETADO
EI MACHO notas É UM CABRA CATREFA COM [7, 8, 10]
BOTE idade MAIS 1 NO QUENGO DE idade
```

### 3.3. Operações Aritméticas e Expressões
- **Soma:** `BOTAR PRA MOER <var> COM <valor>`
- **Subtração:** `RANCAR EM <var> COM <valor>`
- **Multiplicação:** `ESTRIBAR <var> COM <valor>`
- **Operadores em expressões:** `MAIS` (`+`), `MENOS` (`-`), `VEZES` (`*`), `IGUAL A` (`==`), `DIFERENTE DE` (`!=`), `MAIOR QUE` (`>`), `MENOR QUE` (`<`), `MAIOR OU IGUAL A` (`>=`), `MENOR OU IGUAL A` (`<=`).
- **Valores literais:** números inteiros (`7`, `-3`), textos entre aspas (`"oxente"`), booleanos `ARRETADO` (verdadeiro) e `ARIADO` (falso) e listas entre colchetes (`[1, 2, 3]` ou `[]`).
- **Listas em expressões:** `ITEM <indice> DA CATREFA <lista>` (lê um item) e `TAMANHO DA CATREFA <lista>` (quantidade de itens).

### 3.4. Entrada e Saída de Dados
- **Impressão:** `GAITAR <argumentos>`
- **Leitura de número:** `DIABÉISSO NUMERO <mensagem> GUARDADO NO QUENGO DE <var>`
- **Leitura de texto:** `DIABÉISSO <mensagem> GUARDADO NO QUENGO DE <var>`

### 3.5. Controle de Fluxo
- **Enquanto:** `ARRUDIE ENQUANTO <condicao> :` ... `ACABOU O ARRODEIO`
- **Condicional:** `SE <condicao> :` ... `AÍ DENTO :` ... `VÔTE`
- Cada bloco só pode ser fechado pelo seu próprio comando: `SE` fecha com `VÔTE`, `ARRUDIE ENQUANTO` fecha com `ACABOU O ARRODEIO` e `MUNGANGA` fecha com `ACABOU A MUNGANGA`. Cada `SE` aceita no máximo um `AÍ DENTO :`.

### 3.6. Funções (Mungangas)
```ceares
MUNGANGA nome_da_funcao COM (param1, param2) :
    AVISE QUE variavel_global É GLOBAL
    DEVOLVA O TROCO valor_retorno
ACABOU A MUNGANGA

CHAMAR A MUNGANGA nome_da_funcao COM (arg1, arg2)
```
- `DEVOLVA O TROCO` e `AVISE QUE ... É GLOBAL` só podem aparecer dentro de uma `MUNGANGA`.

### 3.7. Listas (Catrefas) e Arquivos JSON (Bodega)
- Inserir no final: `BOTE NO FINAL DA CATREFA <lista> COM <item>`
- Remover por índice: `REMOVA DA CATREFA <lista> NA POSIÇÃO <indice>`
- Atualizar índice: `BOTE <valor> NA POSIÇÃO <indice> DA CATREFA <lista>`
- Ler índice em expressões: `ITEM <indice> DA CATREFA <lista>`
- Tamanho: `TAMANHO DA CATREFA <lista>`
- Salvar JSON: `GRAVAR JSON NA BODEGA <caminho_arquivo> COM <dados>`
- Carregar JSON: `LER JSON DA BODEGA <caminho_arquivo> GUARDADO NO QUENGO DE <var>` *(a variável deve ser uma `CATREFA`)*

---

## 4. Como o Tradutor Funciona (Etapas de Compilação)

O `tradutor.py` segue as mesmas etapas de um compilador, lendo o programa `.ce` linha por linha:

1. **Análise léxica e sintática:** cada linha é comparada com os padrões de comando do Cearês (expressões regulares). Se nenhum padrão reconhece a linha, o tradutor para com `Comando não reconhecido`.
2. **Análise semântica:**
   - **Tabela de símbolos:** guarda o tipo de cada variável declarada com `EI MACHO`, e é usada para barrar atribuições incompatíveis (por exemplo, texto em um `ESTRIBADO`).
   - **Pilha de blocos:** cada `SE`, `ARRUDIE ENQUANTO` e `MUNGANGA` é empilhado e só sai da pilha com o fechamento correto, garantindo que os blocos estejam bem aninhados.
3. **Geração de código:** cada comando válido é convertido para a instrução equivalente em Python, com a indentação definida pela profundidade da pilha de blocos. O resultado é salvo em `exemplos_gerados/<nome>.py`.

### Erros detectados durante a tradução
| Erro | Exemplo |
| :--- | :--- |
| Falta de cabeçalho ou encerramento | programa sem `EI MACHO, PRESTA ATENÇÃO!` ou sem `CABÔ-SE O QUE ERA DOCE!` |
| Comando não reconhecido | `IMPRIMA "oi"` |
| Tipo desconhecido | `EI MACHO x É UM CABRA BANANA` |
| Tipo incompatível | `EI MACHO x É UM CABRA ESTRIBADO COM "texto"` |
| Bloco fechado pelo comando errado | `SE ... :` fechado com `ACABOU O ARRODEIO` |
| Bloco não fechado | `ARRUDIE ENQUANTO ... :` sem `ACABOU O ARRODEIO` |
| `AÍ DENTO :` fora de um `SE` (ou repetido) | dois `AÍ DENTO :` no mesmo `SE` |
| Retorno ou global fora de função | `DEVOLVA O TROCO 1` fora de uma `MUNGANGA` |

---

## 4. Como o Tradutor Funciona (Etapas de Compilação)

O `tradutor.py` segue as mesmas etapas de um compilador, lendo o programa `.ce` linha por linha:

1. **Análise léxica e sintática:** cada linha é comparada com os padrões de comando do Cearês (expressões regulares). Se nenhum padrão reconhece a linha, o tradutor para com `Comando não reconhecido`.
2. **Análise semântica:**
   - **Tabela de símbolos:** guarda o tipo de cada variável declarada com `EI MACHO`, e é usada para barrar atribuições incompatíveis (por exemplo, texto em um `ESTRIBADO`).
   - **Pilha de blocos:** cada `SE`, `ARRUDIE ENQUANTO` e `MUNGANGA` é empilhado e só sai da pilha com o fechamento correto, garantindo que os blocos estejam bem aninhados.
3. **Geração de código:** cada comando válido é convertido para a instrução equivalente em Python, com a indentação definida pela profundidade da pilha de blocos. O resultado é salvo em `exemplos_gerados/<nome>.py`.

### Erros detectados durante a tradução
| Erro | Exemplo |
| Falta de cabeçalho ou encerramento | programa sem `EI MACHO, PRESTA ATENÇÃO!` ou sem `CABÔ-SE O QUE ERA DOCE!` |
| Comando não reconhecido | `IMPRIMA "oi"` |
| Tipo desconhecido | `EI MACHO x É UM CABRA BANANA` |
| Tipo incompatível | `EI MACHO x É UM CABRA ESTRIBADO COM "texto"` |
| Bloco fechado pelo comando errado | `SE ... :` fechado com `ACABOU O ARRODEIO` |
| Bloco não fechado | `ARRUDIE ENQUANTO ... :` sem `ACABOU O ARRODEIO` |
| `AÍ DENTO :` fora de um `SE` (ou repetido) | dois `AÍ DENTO :` no mesmo `SE` |
| Retorno ou global fora de função | `DEVOLVA O TROCO 1` fora de uma `MUNGANGA` |

---

## 5. Dicionário de Termos Usados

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

## 6. Programas do Projeto 2

| **Q1** (1 ponto) | `programas/q1_fatorial.ce` | Fatorial de $N$ via teclado ($0 \le N \le 15$). |
| **Q2** (2 pontos) | `programas/q2_fibonacci.ce` | $N$-ésima posição de Fibonacci ($1 \le N \le 10$). |
| **Q3** (2 pontos) | `programas/q3_hanoi.ce` | Torre de Hanói para 6 discos (63 movimentos). |
| **Q4** (2 pontos) | `programas/q4_ordenacao.ce` | Leitura e ordenação de $N$ inteiros ($0 \le N < 100$). |
| **Q5** (3 pontos) | `programas/q5_crud_json.ce` | CRUD completo de lista de informações salvo em `bodega.json`. |

---

## 7. Como Executar os Programas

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
