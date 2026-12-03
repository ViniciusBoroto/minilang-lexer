# Retrospectiva do Trabalho Final

## Decisões

A gente separou cada etapa num arquivo dentro de `minilang/` (lexer, parser, semântico, RI, bytecode e VM). Foi isso que deixou dividir o trabalho em blocos, cada um com o seu teste, sem um ficar esperando o outro.

Não começamos do zero. O lexer veio do Trabalho 03, o parser do Trabalho 04 e a análise semântica da atividade da Aula 10. Em cima disso entrou `bool`, `AND`/`OR`, blocos, `if`/`else` e `while`.

O semântico não para no primeiro erro, ele junta todos e mostra de uma vez (dá pra ver no `final_erro_semantico.min`). O parser continua parando no primeiro, igual já era no Trabalho 04.

Na RI os saltos usam nome de rótulo. Quem troca o nome pelo índice é o bytecode, em duas passadas: primeiro gera tudo com os nomes e depois resolve.

O bytecode é um JSON. É fácil de abrir e conferir na mão, e a VM roda só com o `.bc`, sem precisar do `.min`. O campo `origem` guarda linha e coluna de cada instrução, então um erro de execução como divisão por zero aponta o lugar certo no fonte.

A VM é de pilha e cada posição da memória tem tipo. O `STORE` confere o tipo, ler uma posição que nunca foi escrita dá erro, e tem um limite de passos pra não ficar preso em laço infinito.

Dois cuidados por causa do Python: `True` também é `int`, então a VM compara o tipo exato (`tipo_do_valor`) em vez de usar `isinstance`; e a divisão não usa float, ela divide os módulos e acerta o sinal depois, pra `(0 - 7) / 2` dar `-3`.

## Dificuldades

Juntar sete pessoas no mesmo repositório deu trabalho. Alguns commits foram parar em outras branches (os exemplos caíram na `main`, por exemplo) e tiveram que ser trazidos pra `trabalho-final` perto do prazo.

O bloco 5 era o coração da VM e era ele que liberava os testes de integração. Tinha muita coisa junta ali: pilha, memória, saltos, chamada das operações e todos os erros de execução. Por isso o João e o Vinicius dividiram e fizeram juntos, indo instrução por instrução contra os testes até passar tudo.

Algumas regras da MiniLang deram trabalho pra acertar: escopo de bloco com sombreamento de variável, variável sem inicializador começando com `0`/`false`, `AND`/`OR` sem curto-circuito (por isso `false AND (1 / 0 > 0)` dá divisão por zero) e a ordem dos rótulos no `while`.

## O que dava pra melhorar

- Fazer o parser se recuperar de erro e mostrar mais de um erro sintático por vez.
- Umas otimizações simples na RI, tipo calcular constante em tempo de compilação e tirar temporário e salto desnecessário.
- Reaproveitar as posições de memória de temporários e de variáveis de bloco que já acabou.
- Operador unário, `for`, `break`/`continue` e funções, que ficaram fora do escopo.
- Revisar antes de juntar na branch de entrega, pra não ter commit caindo em branch errada.
