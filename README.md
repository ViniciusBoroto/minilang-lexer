# Trabalho 02: Analisador Sintático da MiniLang

## Trabalhos e branches

Cada trabalho da disciplina fica na sua própria branch:

| Trabalho (Moodle) | Branch | Prazo |
|---|---|---|
| Trabalho 03 - Analisador Léxico (AP1) | `trabalho-03-lexer` | 22/09/2026 |
| Trabalho 04 - Analisador Sintático (Aula 09) | `trabalho-04-sintatico` | 02/11/2026 |
| Atividade da Aula 10 - Análise Semântica | `analise-semantica` | - |
| Trabalho Final - Compilador e Máquina Virtual (Aula 12) | `trabalho-final` (ainda não criada) | 02/12/2026 |

Os Trabalhos 01 e 02 do Moodle não são de código, por isso não estão aqui.

**Esta branch:** Trabalho 04 - Analisador Sintático (o PDF da aula chama de Trabalho 02).

---

Implementação de um **Parser Descendente Recursivo** para a linguagem MiniLang, que recebe os tokens do analisador léxico, valida a estrutura sintática segundo a gramática formal LL(1) e constrói a **Árvore Sintática Abstrata (AST)**.

---

## Integrantes da Equipe
- **Duda / Rafael:** RA 2017560
- **João:** RA 2007857
- **Kauã Vinicius:** RA 2018097
- **Luan:** RA 2017588
- **Vinicius Boroto:** RA 2017230
- **Matheus Hespanhol:** RA 2017301
- **Thiagão:** RA 2017597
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
