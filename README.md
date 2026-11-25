# Avaliação Lexer MiniLang - Trabalho 03

## Trabalhos e branches

Cada trabalho da disciplina fica na sua própria branch:

| Trabalho (Moodle) | Branch | Prazo |
|---|---|---|
| Trabalho 03 - Analisador Léxico (AP1) | `trabalho-03-lexer` | 22/09/2026 |
| Trabalho 04 - Analisador Sintático (Aula 09) | `trabalho-04-sintatico` | 02/11/2026 |
| Atividade da Aula 10 - Análise Semântica | `analise-semantica` | - |
| Trabalho Final - Compilador e Máquina Virtual (Aula 12) | `trabalho-final` (ainda não criada) | 02/12/2026 |

Os Trabalhos 01 e 02 do Moodle não são de código, por isso não estão aqui.

**Esta branch:** Trabalho 03 - Analisador Léxico.

---

## Integrantes
- Vinícius: scan_tokens/scan_token + integração + entrega
- João: advance/peek/peek_next/match/at_end + posições
- Kauã: identifier + palavras reservadas
- Moura: number + literais inteiros
- Luan: operadores/delimitadores + line_comment + whitespace
- Matheus: tokens/diagnósticos + main.py + examples
- Thiagão: testes + arguição individual

## Comandos
python -m unittest discover -s tests -v
python main.py examples/programa.min

## Organização
- minilang/tokens.py: Token(tipo, lexema, linha, coluna) e Diagnostic(símbolo, linha, coluna, mensagem)
- minilang/lexer.py: cursor source/start/current, posição line/column, operações obrigatórias
- main.py: lê o arquivo, roda scan_tokens, imprime tokens e erros
- tests/test_lexer.py: casos do enunciado (intx, 007, ===, !, //, posições, @x)
- examples/programa.min: programa de exemplo

## Limitações
- Sem re, split, geradores ou libs de tokenização; alfabeto com tabelas explícitas
- CR isolado conta como quebra de linha; CRLF vira um NL só
- TAB anda uma coluna; coluna começa em 1

# Tabela de exemples
## Tokenização

| Nome do Arquivo | Entrada | Resultado essencial | Ponto observado |
| --- | --- | --- | --- |
| `palavras.min` | `int intx ifx while` | KW_INT("int"), IDENT("intx"), IDENT("ifx"), KW_WHILE("while"), EOF | o identificador completo é consumido antes da consulta de palavras reservadas |
| `numeros.min` | `007 -10 +7` | INT_LITERAL("007"), MINUS, INT_LITERAL("10"), PLUS, INT_LITERAL("7"), EOF | zeros à esquerda e sinais separados |
| `lexemas.min` | `2total total-2` | INT_LITERAL("2"), IDENT("total"), IDENT("total"), MINUS, INT_LITERAL("2"), EOF | lexemas sucessivos válidos |
| `operadores1.min` | `= == ===` | ASSIGN, EQUAL_EQUAL, EQUAL_EQUAL, ASSIGN, EOF | operadores com prefixos comuns |
| `operadores2.min` | `!= ! <==` | BANG_EQUAL, diagnóstico para !, LESS_EQUAL, ASSIGN, EOF | ! isolado é inválido |
| `divisao.min` | `a/b` | IDENT("a"), SLASH, IDENT("b"), EOF | divisão |
| `comentario1.min` | `//` | EOF | comentário vazio válido |
| `comentario2.min` | `///x` | EOF | todo o trecho pertence ao comentário |
| `delimitadores.min` | `{print(x);}` | LBRACE, KW_PRINT, LPAREN, IDENT("x"), RPAREN, SEMICOLON, RBRACE, EOF | delimitadores e palavra reservada |
| `vazio.min` | entrada vazia | EOF em 1:1 | nenhum outro token ou diagnóstico |

## Posições e diagnósticos

| Nome do Arquivo | Entrada | Resultado esperado |
| --- | --- | --- |
| `posicao.min` | `int\n valor` | KW_INT em 1:1; IDENT("valor") em 2:3; EOF em 2:8 |
| `erro_arroba.min` | `@x` | diagnóstico para @ em 1:1; IDENT("x") em 1:2; EOF em 1:3 |
| `comentario_linha.min` | `// comentário\n while` | KW_WHILE em 2:3; EOF em 2:8 |
| `multiplos_erros.min` | `a//x\n >==b` | IDENT("a") em 1:1; GREATER_EQUAL em 2:3; ASSIGN em 2:5; IDENT("b") em 2:6; EOF em 2:7 |


# Tabela de Verificação individual: exemplos

| Nome do Arquivo | Tipo | Entrada ou questão | Resposta de referência |
| --- | --- | --- | --- |
| `codigo.min` | Tokenização | `if(total2>=10){print(total2);}` | KW_IF, LPAREN, IDENT, GREATER_EQUAL, INT_LITERAL, RPAREN, LBRACE, KW_PRINT, LPAREN, IDENT, RPAREN, SEMICOLON, RBRACE, EOF |
| `atribuicao.min` | Tokenização | `intx===007;` | IDENT("intx"), EQUAL_EQUAL, ASSIGN, INT_LITERAL("007"), SEMICOLON, EOF |
| `identificadores.min` | Tokenização | `while1 != while` | IDENT("while1"), BANG_EQUAL, KW_WHILE, EOF |
| `lexemas_colados.min` | Tokenização | `2if <= 03` | INT_LITERAL("2"), KW_IF, LESS_EQUAL, INT_LITERAL("03"), EOF |
| `erros_sequencia.min` | Erros e continuidade | `! @ !=` | diagnóstico para ! em 1:1; diagnóstico para @ em 1:3; BANG_EQUAL em 1:5; EOF em 1:7 |
| `caractere_invalido.min` | Identificador ASCII | `vãlor` | IDENT("v") em 1:1; diagnóstico para ã em 1:2; IDENT("lor") em 1:3; EOF em 1:6 |
| `bloco.min` | Posições | `int x;\nif(x<10){\n print(x);\n}` | KW_INT em 1:1; IDENT("x") da declaração em 1:5; KW_IF em 2:1; LESS em 2:5; KW_PRINT em 3:3; RBRACE em 4:1; EOF em 4:2 |
| `tabulacao.min` | TAB | `\tprint` | KW_PRINT em 1:2; EOF em 1:7 |
| `rastreamento.min` | Rastreamento | `===` | a primeira iteração consome == e emite EQUAL_EQUAL; a segunda consome = e emite ASSIGN; depois o lexer emite EOF |