# Guia da equipe (7 pessoas)

## Vinícius: scan_tokens + scan_token
Arquivo: minilang/lexer.py (scan_tokens, scan_token)
Fazer: revisar o laço principal, garantir start/line/column antes de cada token, garantir 1 EOF no fim, montar o zip AP1_GrupoXX.zip.
Exemplo para defender: explicar === virando EQUAL_EQUAL + ASSIGN.

## João: advance/peek/peek_next/match/at_end
Arquivo: minilang/lexer.py (at_end, advance, peek, peek_next, match)
Fazer: garantir que advance atualiza linha/coluna num lugar só, que match usa advance, que cada iteração consome algo.
Exemplo para defender: diferença entre peek (só olha) e match (olha e consome).

## Kauã: identifier + palavras reservadas
Arquivo: minilang/lexer.py (identifier, KEYWORDS)
Fazer: consumir o nome todo antes de olhar a tabela; int, print, if, else e while só valem quando o lexema inteiro é igual.
Exemplo para defender: intx/ifx/while1 são IDENT por causa do maior casamento.

## Moura: number + literais inteiros
Arquivo: minilang/lexer.py (number)
Fazer: consumir só dígitos; zeros à esquerda ok; + e - são tokens separados.
Exemplo para defender: 007 é um INT_LITERAL só; -10 é MINUS + INT_LITERAL.

## Luan: operadores + comentário + espaço
Arquivo: minilang/lexer.py (trecho de = ! < > / e SINGLE, line_comment)
Fazer: cobrir == != <= >=, / sozinho vs // comentário, descartar espaço sem gerar token.
Exemplo para defender: ///x inteiro é comentário; ! sozinho é erro.

## Matheus: saída + main
Arquivos: minilang/tokens.py, main.py, examples/programa.min
Fazer: token tem tipo/lexema/linha/coluna; diagnóstico tem símbolo/linha/coluna/mensagem; main imprime tudo.
Exemplo para defender: onde fica o EOF (posição após o último símbolo).

## Thiagão: testes + arguição
Arquivos: tests/test_lexer.py, este guia
Fazer: rodar unittest, acrescentar caso com TAB e com ã, ensaiar as perguntas da seção 6 com cada membro.
Exemplo para defender: 2total vira INT 2 + IDENT total sem erro léxico; @ já foi consumido antes do diagnóstico.

