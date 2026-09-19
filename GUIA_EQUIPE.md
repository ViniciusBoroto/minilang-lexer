# Guia da equipe (6 pessoas)

## Pessoa 1 - lider: scan_tokens + scan_token
Arquivo: minilang/lexer.py (scan_tokens, scan_token)
Fazer: revisar o laco principal, garantir start/line/column antes de cada token, garantir 1 EOF no fim, montar o zip AP1_GrupoXX.zip.
Exemplo para defender: explicar === virando EQUAL_EQUAL + ASSIGN.

## Pessoa 2 - base: advance/peek/peek_next/match/at_end
Arquivo: minilang/lexer.py (at_end, advance, peek, peek_next, match)
Fazer: garantir que advance atualiza linha/coluna num lugar so, que match usa advance, que cada iteracao consome algo.
Exemplo para defender: diferenca entre peek (so olha) e match (olha e come).

## Pessoa 3 - identifier + number
Arquivo: minilang/lexer.py (identifier, number, KEYWORDS)
Fazer: consumir nome todo antes de olhar a tabela; numero consome so digitos; zeros a esquerda ok.
Exemplo para defender: intx/ifx/while1 sao IDENT por causa do maior casamento.

## Pessoa 4 - operadores + comentario + espaco
Arquivo: minilang/lexer.py (trecho de = ! < > / e SINGLE, line_comment)
Fazer: cobrir == != <= >=, / sozinho vs // comentario, descartar espaco sem gerar token.
Exemplo para defender: ///x inteiro e comentario; ! sozinho e erro.

## Pessoa 5 - saida + main
Arquivos: minilang/tokens.py, main.py, examples/programa.min
Fazer: token tem tipo/lexema/linha/coluna; diagnostico tem simbolo/linha/coluna/mensagem; main imprime tudo.
Exemplo para defender: onde fica o EOF (posicao apos o ultimo simbolo).

## Pessoa 6 - testes + arguicao
Arquivos: tests/test_lexer.py, este guia
Fazer: rodar unittest, acrescentar caso com TAB e com v com acento, ensaiar as 14 perguntas da secao 6 com cada membro.
Exemplo para defender: 2total vira INT 2 + IDENT total sem erro lexico; @ ja foi consumido antes do diagnostico.
