# Trabalho 02: Analisador Sintático da MiniLang

Implementação de um **Parser Descendente Recursivo** para a linguagem MiniLang, que recebe os tokens do analisador léxico, valida a estrutura sintática segundo a gramática formal LL(1) e constrói a **Árvore Sintática Abstrata (AST)**.

---

## Integrantes da Equipe
- **Duda / Rafael:** Modelagem dos nós da AST e visualizador textual (`minilang/ast.py`)
- **João:** Infraestrutura do cursor de tokens e métodos base (`minilang/parser.py`)
- **Kauã:** Regras de alta precedência `fator` e `termo` (`*`, `/`, identificadores, números e parênteses)
- **Luan:** Regra de menor precedência `expressao` e associatividade à esquerda (`+`, `-`)
- **Vinicius:** Regras de comandos (`declaracao`, `atribuicao`, `saida`) e nó raiz `programa`
- **Matheus:** Tratamento de erros sintáticos (Fail-Fast) e integração na CLI (`main.py`)
- **Thiagão:** Bateria de testes automatizados (`tests/test_parser.py`) e arquivos de exemplo

---

## Instruções de Execução

### 1. Executar a Suíte de Testes Automatizados
Para rodar todos os testes (léxicos e sintáticos):
```bash
python -m unittest discover -s tests -v
```

### 2. Executar um Programa MiniLang
```bash
python main.py <caminho_do_arquivo.min>
```

---

## Entregáveis do Slide

### 1. Exemplo de AST Produzida (Slide 2)
Entrada (`examples/programa_slide2.min`):
```text
int x;
x = 2 + 3 * 4;
print(x);
```

Execução:
```bash
python main.py examples/programa_slide2.min
```

Saída:
```text
--- AST PRODUZIDA ---
Programa
  Declaracao(x)
  Atribuicao(x)
    Binaria(+)
      Inteiro(2)
      Binaria(*)
        Inteiro(3)
        Inteiro(4)
  Saida
    Variavel(x)
---------------------
Análise sintática concluída com sucesso!
```

### 2. Exemplo de Diagnóstico Sintático (Slide 6)
Entrada (`examples/erro_sintatico.min`):
```text
print(2 + );
```

Execução:
```bash
python main.py examples/erro_sintatico.min
```

Saída:
```text
Erro sintático em 1:11 - Esperado número, identificador ou '('
Token encontrado: RPAREN(')')
```
*A política adotada é **Fail-Fast**: o parser encerra a análise no primeiro erro sintático encontrado, informando linha, coluna e token rejeitado.*

---

## Tabela de Verificação dos Casos do Slide 6

| Entrada | Arquivo de Teste | Resultado Esperado | Status |
| :--- | :--- | :--- | :---: |
| `print(2 + 3 * 4);` | `examples/expressao_precedencia.min` | Soma na raiz, produto à direita | ✅ Passou |
| `print((2 + 3) * 4);` | `examples/expressao_parenteses.min` | Produto na raiz, soma à esquerda | ✅ Passou |
| `print(10 - 3 - 2);` | `examples/expressao_associatividade.min` | Agrupamento `((10 - 3) - 2)` | ✅ Passou |
| `print(2 + );` | `examples/erro_sintatico.min` | Erro sintático em 1:11 no token `)` | ✅ Passou |
| `print(y);` | `examples/expressao_variavel.min` | Sintaticamente válido `Saida(Variavel(y))` | ✅ Passou |
| Entrada vazia `""` | `examples/vazio.min` | `Programa([])` | ✅ Passou |
| Programa Slide 2 | `examples/programa_slide2.min` | `Declaracao(x)`, `Atribuicao(x)`, `Saida` | ✅ Passou |

---

## Estrutura do Projeto
```text
minilang-lexer/
├── minilang/
│   ├── tokens.py        # Token e Diagnostic (Trabalho 01)
│   ├── lexer.py         # Analisador Léxico (Trabalho 01)
│   ├── ast.py           # Classes dos nós da AST e formatador hierárquico
│   └── parser.py        # Parser descendente recursivo LL(1)
├── tests/
│   ├── test_lexer.py    # Testes do lexer
│   └── test_parser.py   # Testes automatizados do parser
├── examples/            # Arquivos de teste .min (casos dos slides)
├── main.py              # Ponto de entrada: Lexer -> Parser -> AST / Diagnóstico
└── README.md            # Documentação e instruções de execução
```
