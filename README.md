# Trabalho Final: Compilador para Bytecode e Máquina Virtual da MiniLang

## Trabalhos e branches

| Trabalho (Moodle) | Branch | Prazo |
|---|---|---|
| Trabalho 03 - Analisador Léxico (AP1) | `trabalho-03-lexer` | 22/09/2026 |
| Trabalho 04 - Analisador Sintático (Aula 09) | `trabalho-04-sintatico` | 02/11/2026 |
| Atividade da Aula 10 - Análise Semântica | `analise-semantica` | - |
| Trabalho Final - Compilador e Máquina Virtual (Aula 12) | `trabalho-final` | **02/12/2026** |

**Esta branch:** Trabalho Final. Enunciado: `Aula 12 - Trabalho Final MiniLang.pdf` no Moodle.

---

## Divisão do trabalho

Já está pronto: lexer, parser e AST estendidos, análise semântica completa (bloco 1), RI dos comandos simples (bloco 2), os comandos `main.py`, `compilador.py` e `vm.py` e os formatos da RI e do bytecode.

Falta o que está abaixo. **Nenhum bloco depende de outro**, então todo mundo pode começar já. Cada bloco mexe em um arquivo só e já tem os testes prontos esperando.

| Bloco | Arquivo | O que fazer | Teste | Sugestão |
|---|---|---|---|---|
| 3 | `minilang/ri.py` | RI de `if`/`else` e `while` (rótulos e saltos) | `test_bloco3_ri_controle.py` | Luan |
| 4 | `minilang/bytecode.py` | `gerar_bytecode`: RI → instruções e resolver os saltos | `test_bloco4_bytecode.py` | Duda / Rafael |
| 5 | `minilang/vm.py` | `VM.executar`: laço, pilha, memória, saltos e `PRINT` | `test_bloco5_vm.py` | João |
| 6 | `minilang/vm.py` | `VM.operacao` e `dividir` | `test_bloco6_operacoes.py` | Kauã |
| 7a | `examples/final_*.min` | exemplos válidos | - | Matheus |
| 7b | `examples/final_erro_*.min` | exemplos com erro | - | Thiagão |
| 8 | `evidencias/`, README, `RETROSPECTIVA.md` | `.bc` gerado, evidências, contribuições e retrospectiva | `test_bloco7_integracao.py` | Vinicius |

A coluna "Sugestão" é só uma ideia, troquem à vontade. O bloco 8 junta tudo no final, então fica com o Vinicius.

### Passo a passo

1. `git checkout trabalho-final && git pull`
2. Abra o arquivo do bloco. O comentário `# BLOCO N` explica o que falta e o formato esperado.
3. No arquivo de teste do bloco, **apague a linha `@unittest.skip(...)`**.
4. Implemente até passar: `python -m unittest discover -s tests`. A suíte inteira tem que ficar `OK`.
5. Commit com o **seu** git e uma mensagem curta, ex.: `vm: operacoes e divisao`.
6. `git pull --rebase && git push`

### Regras do código

- Mexa **só no arquivo do seu bloco** (e tire o skip do seu teste). Não altere `lexer.py`, `parser.py`, `ast.py`, `semantico.py`, `compilacao.py`, os comandos da raiz nem testes de outros blocos. Achou bug? Avise no grupo.
- Não mude os formatos: as tuplas da RI (topo de `ri.py`), o JSON do bytecode e os nomes e parâmetros das funções que já existem.
- Não mude os casos de teste. Se algum parecer errado, fale no grupo.
- Mantenha o estilo do resto: só biblioteca padrão, nomes em português sem acento, funções curtas com `if`/`elif`, sem type hints, sem classes ou arquivos novos sem necessidade.
- Comentário só quando a regra não é óbvia, curto e em português sem acento. Sem docstring longa, sem print de debug.
- Mensagens de erro curtas como as que já existem (`'x' nao foi declarado`).
- Não reformate nem "melhore" código fora do seu bloco.

### Detalhes de cada bloco

**Bloco 3 (RI de controle).** Seção E do enunciado. Use `novo_rotulo()`. `if`: `IF_FALSE cond GOTO fim` (com `else`: pula pro `else`, e o ramo verdadeiro termina com `GOTO fim`). `while`: rótulo **antes** da condição, `IF_FALSE` pro fim e `GOTO` de volta pro início. A ordem dos rótulos está nos testes.

**Bloco 4 (bytecode).** Seção F. O passo a passo está no comentário de `gerar_bytecode`. São duas passagens: primeiro gera com o nome dos rótulos, depois troca pelo índice. Sempre termina com `HALT`.

**Bloco 5 (VM, laço).** Seção F. `pc`, pilha e memória novos a cada `executar`. As operações binárias tiram `b` e depois `a` da pilha e chamam `self.operacao` (bloco 6). Todo erro é `ErroExecucao(mensagem, onde)`, com `onde = self.origem[pc]`.

**Bloco 6 (VM, operações).** Seções D e F. Em Python `True` também é `int`, então confira o tipo com `tipo_do_valor`. A divisão trunca em direção a zero **sem float**: `(0 - 7) / 2 == -3`. `AND`/`OR` não têm curto-circuito, porque os dois lados já chegam calculados.

**Bloco 7a (exemplos válidos).** Seções 3 e C. Crie em `examples/`:
- `final_slide.min`: o exemplo da seção 3.1 (saída `14`);
- `final_laco.min`: o da seção 3.9 (saída `2`, `1`, `true`);
- `final_if_else.min`: `if`/`else` e o sombreamento da seção C (saída `7`, `true`, `7`).

**Bloco 7b (exemplos com erro).** Tabela "Casos inválidos" da seção G. Crie em `examples/`:
- `final_erro_lexico.min`: com um `@`;
- `final_erro_sintatico.min`: por exemplo `if (true) print(1);`;
- `final_erro_semantico.min`: alguns erros semânticos no mesmo arquivo (ex.: `z = y + 1;`, `int x; x = true;`, `if (1) { }`);
- `final_divisao_zero.min`: `print(false AND (1 / 0 > 0));`.

**Bloco 8 (entrega, Vinicius).** Seção 6. Quando os outros blocos estiverem prontos:
- tirar o skip de `test_bloco7_integracao.py` e conferir que passa;
- gerar o bytecode: `python compilador.py examples/final_laco.min -o examples/final_laco.bc`;
- gerar as evidências: `python main.py examples/final_laco.min --etapas > evidencias/final_laco.txt`;
- preencher a tabela de contribuições abaixo;
- escrever o `RETROSPECTIVA.md` com as decisões, dificuldades e melhorias de cada um.

---

## Integrantes e contribuições

| Integrante | RA | Contribuição |
|---|---|---|
| Duda / Rafael | 2017560 | |
| João | 2007857 | |
| Kauã Vinicius | 2018097 | |
| Luan | 2017588 | |
| Vinicius Boroto | 2017230 | base (lexer, parser, AST, comandos e formatos), análise semântica e RI dos comandos simples |
| Matheus Hespanhol | 2017301 | |
| Thiagão | 2017597 | |

---

## Ambiente e uso

Python 3.8 ou mais novo, sem dependências externas. Rode tudo na pasta raiz do projeto.

```bash
python compilador.py programa.min -o programa.bc     # compila e salva o bytecode
python vm.py programa.bc                             # executa o bytecode (sem precisar do .min)
python main.py programa.min                          # compila e executa
python main.py programa.min --etapas                 # mostra tokens, simbolos, AST anotada, RI, bytecode e saida
python -m unittest discover -s tests -v              # testes
```

Se a compilação der erro, o programa não é executado e o `compilador.py` apaga um `.bc` antigo com o mesmo nome.

## Organização

```
minilang/
  lexer.py       analise lexica (Trabalho 03 + bool, true/false, AND, OR)
  parser.py      analise sintatica descendente recursiva, monta a AST
  ast.py         classes da AST e impressao da arvore
  semantico.py   tabela de simbolos por escopo, vinculos e tipos
  ri.py          representacao intermediaria                         (bloco 3)
  bytecode.py    RI -> bytecode, salvar e carregar JSON               (bloco 4)
  vm.py          maquina virtual de pilha                            (blocos 5 e 6)
  compilacao.py  junta as etapas do compilador
compilador.py    comando do compilador
vm.py            comando da VM
main.py          compila e executa
tests/           test_base_* (base) e test_blocoN_* (um por bloco)
```

## Formato do bytecode

O arquivo `.bc` é um JSON:

```json
{
 "versao": 1,
 "instrucoes": [["PUSH_INT", 0], ["STORE", 0], ["LOAD", 0], ["PRINT", null], ["HALT", null]],
 "memoria": ["int"],
 "origem": [[1, 5], [1, 5], null, [3, 1], null]
}
```

- `instrucoes`: lista de `[opcode, argumento]` (`null` quando não tem). Nos saltos, o argumento é o índice da instrução de destino.
- `memoria`: tipo de cada posição. Cada variável e cada temporário tem a sua.
- `origem`: `[linha, coluna]` no fonte de cada instrução, ou `null`.

## Código reaproveitado

- Lexer do Trabalho 03 e parser do Trabalho 04, estendidos com booleanos, `AND`/`OR`, blocos, `if`/`else`, `while` e os níveis de precedência da seção B.
- Análise semântica da atividade da Aula 10 (branch `analise-semantica`).
- A branch `feature/repeticaocondicao` (Luan) também tem `if`/`while`, mas inclui `for` e saiu do parser antigo, por isso não foi juntada.

## Limitações

- O parser para no primeiro erro sintático.
- Fora do escopo, como pede o enunciado: funções, strings, vetores, entrada de dados, `for`, `break`, `continue` e operadores unários (use `0 - 7`).
