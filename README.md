# Avaliacao Lexer MiniLang - Trabalho 03

## Integrantes
- Pessoa 1 (lider): scan_tokens/scan_token + integracao + entrega
- Pessoa 2: advance/peek/peek_next/match/at_end + posicoes
- Pessoa 3: identifier/number + palavras reservadas
- Pessoa 4: operadores/delimitadores + line_comment + whitespace
- Pessoa 5: tokens/diagnosticos + main.py + examples
- Pessoa 6: testes + arguicao individual

Troque pelos nomes do grupo antes de zipar.

## Comandos
python -m unittest discover -s tests -v
python main.py examples/programa.min

## Organizacao
- minilang/tokens.py: Token(tipo, lexema, linha, coluna) e Diagnostic(simbolo, linha, coluna, mensagem)
- minilang/lexer.py: cursor source/start/current, posicao line/column, operacoes obrigatorias
- main.py: le o arquivo, roda scan_tokens, imprime tokens e erros
- tests/test_lexer.py: casos do enunciado (intx, 007, ===, !, //, posicoes, @x)
- examples/programa.min: programa de exemplo

## Limitacoes
- Sem re, split, geradores ou libs de tokenizacao; alfabeto com tabelas explicitas
- CR isolado conta como quebra de linha; CRLF vira um NL so
- TAB anda uma coluna; coluna comeca em 1
