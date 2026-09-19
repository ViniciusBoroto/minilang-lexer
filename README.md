# Avaliação Lexer MiniLang - Trabalho 03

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

