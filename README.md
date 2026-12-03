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

A base (lexer, parser e AST estendidos, análise semântica, RI dos comandos simples, os comandos `main.py`, `compilador.py` e `vm.py` e os formatos da RI e do bytecode) foi montada primeiro. O resto a gente dividiu em blocos, cada um num arquivo e com o seu arquivo de teste:

| Bloco | Arquivo | O que é | Teste | Quem fez |
|---|---|---|---|---|
| 3 | `minilang/ri.py` | RI de `if`/`else` e `while` | `test_bloco3_ri_controle.py` | Luan |
| 4 | `minilang/bytecode.py` | RI para bytecode e resolução dos saltos | `test_bloco4_bytecode.py` | Duda / Rafael |
| 5 | `minilang/vm.py` | laço da VM: pilha, memória, saltos e `PRINT` | `test_bloco5_vm.py` | João / Vinicius |
| 6 | `minilang/vm.py` | operações da VM e divisão | `test_bloco6_operacoes.py` | Kauã |
| 7a | `examples/final_*.min` | exemplos válidos | `test_bloco7_integracao.py` | Matheus |
| 7b | `examples/final_erro_*.min` | exemplos com erro | `test_bloco7_integracao.py` | Thiagão |
| 8 | `evidencias/`, README, `RETROSPECTIVA.md` | bytecode gerado, evidências e documentação | - | Vinicius |

---

## Integrantes e contribuições

| Integrante | RA | Contribuição |
|---|---|---|
| Duda / Rafael | 2017560 | classes da AST e formatador textual; bytecode: geração das instruções e resolução dos saltos (bloco 4) |
| João | 2007857 | laço da VM (bloco 5), dividido e feito junto com o Vinicius |
| Kauã Vinicius | 2018097 | regras de fator/termo no parser do Trabalho 04; operações da VM e divisão truncada (bloco 6) |
| Luan | 2017588 | associatividade das expressões no Trabalho 04; RI de `if`/`else` e `while` (bloco 3) |
| Vinicius Boroto | 2017230 | base (lexer, parser, AST, comandos e formatos), análise semântica, RI dos comandos simples, laço da VM (bloco 5, junto com o João) e entrega (bloco 8) |
| Matheus Hespanhol | 2017301 | integração lexer/parser/AST na main do Trabalho 04; exemplos válidos (bloco 7a) |
| Thiagão | 2017597 | testes do lexer e do parser; exemplos com erro léxico, sintático, semântico e de execução (bloco 7b) |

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

Artefatos de um programa válido (`examples/final_laco.min`): bytecode em `examples/final_laco.bc` e evidências (tokens, símbolos, AST anotada, RI, bytecode e saída da VM, todos da mesma compilação) em `evidencias/final_laco.txt`. A retrospectiva está em `RETROSPECTIVA.md`.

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
