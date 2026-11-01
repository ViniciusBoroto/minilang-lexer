# Divisão do Analisador Sintático - MiniLang

Galera, já criei e subi a branch `MinilagAtiividade2` no GitHub com a minha parte (`fator` e `termo`) commitada.

> ⚠️ **PASSO OBRIGATÓRIO PARA TODOS ANTES DE COMEÇAR:**  
> Para não commitar na branch errada (como `main`), todo mundo precisa mudar para a branch da atividade:  
> ```bash
> git fetch origin
> git checkout MinilagAtiividade2
> git pull origin MinilagAtiividade2
> ```

Abaixo está o que cada um tem que fazer, o código para colar, o comando do git e a resposta da pergunta do professor para a apresentação.

---

## 1. Duda (Nós da AST e formatador)
**Arquivo:** `minilang/ast.py`

Código:
```python
class NoAST:
    pass

class Programa(NoAST):
    def __init__(self, comandos):
        self.comandos = list(comandos)
    def __repr__(self):
        return f"Programa({self.comandos})"
    def __eq__(self, other):
        return isinstance(other, Programa) and self.comandos == other.comandos

class Declaracao(NoAST):
    def __init__(self, nome):
        self.nome = nome
    def __repr__(self):
        return f"Declaracao({self.nome})"
    def __eq__(self, other):
        return isinstance(other, Declaracao) and self.nome == other.nome

class Atribuicao(NoAST):
    def __init__(self, nome, expressao):
        self.nome = nome
        self.expressao = expressao
    def __repr__(self):
        return f"Atribuicao({self.nome}, {self.expressao})"
    def __eq__(self, other):
        return isinstance(other, Atribuicao) and self.nome == other.nome and self.expressao == other.expressao

class Saida(NoAST):
    def __init__(self, expressao):
        self.expressao = expressao
    def __repr__(self):
        return f"Saida({self.expressao})"
    def __eq__(self, other):
        return isinstance(other, Saida) and self.expressao == other.expressao

class Binaria(NoAST):
    def __init__(self, operador, esquerda, direita):
        self.operador = operador
        self.esquerda = esquerda
        self.direita = direita
    def __repr__(self):
        return f"Binaria({self.operador}, {self.esquerda}, {self.direita})"
    def __eq__(self, other):
        return (isinstance(other, Binaria) and self.operador == other.operador and 
                self.esquerda == other.esquerda and self.direita == other.direita)

class Inteiro(NoAST):
    def __init__(self, valor):
        self.valor = int(valor)
    def __repr__(self):
        return f"Inteiro({self.valor})"
    def __eq__(self, other):
        return isinstance(other, Inteiro) and self.valor == other.valor

class Variavel(NoAST):
    def __init__(self, nome):
        self.nome = nome
    def __repr__(self):
        return f"Variavel({self.nome})"
    def __eq__(self, other):
        return isinstance(other, Variavel) and self.nome == other.nome

def formatar_ast(no, nivel=0):
    indent = "  " * nivel
    if isinstance(no, Programa):
        linhas = [f"{indent}Programa"]
        for cmd in no.comandos:
            linhas.append(formatar_ast(cmd, nivel + 1))
        return "\n".join(linhas)
    elif isinstance(no, Declaracao):
        return f"{indent}Declaracao({no.nome})"
    elif isinstance(no, Atribuicao):
        return f"{indent}Atribuicao({no.nome})\n{formatar_ast(no.expressao, nivel + 1)}"
    elif isinstance(no, Saida):
        return f"{indent}Saida\n{formatar_ast(no.expressao, nivel + 1)}"
    elif isinstance(no, Binaria):
        return f"{indent}Binaria({no.operador})\n{formatar_ast(no.esquerda, nivel + 1)}\n{formatar_ast(no.direita, nivel + 1)}"
    elif isinstance(no, Inteiro):
        return f"{indent}Inteiro({no.valor})"
    elif isinstance(no, Variavel):
        return f"{indent}Variavel({no.nome})"
    return f"{indent}{repr(no)}"

def visualizar_ast(no, nivel=0):
    print(formatar_ast(no, nivel))
```

Comando Git:
```bash
git add minilang/ast.py
git commit -m "criar classes da ast e formatador textual"
git push origin MinilagAtiividade2
```

Pergunta do professor: *Por que a AST não guarda parênteses e ponto e vírgula?*  
Resposta: *Porque parênteses e ponto e vírgula só servem na análise concreta para agrupar e delimitar comandos. Na árvore abstrata, a própria hierarquia pai-filho já define a precedência e a separação dos comandos.*

---

## 2. João (Infraestrutura do cursor)
**Arquivo:** `minilang/parser.py` (métodos base)

Código:
```python
class ParserError(Exception):
    def __init__(self, token, mensagem):
        self.token = token
        self.mensagem = mensagem
        super().__init__(
            f"Erro sintático em {token.linha}:{token.coluna} - {mensagem}. "
            f"Encontrado: {token.tipo}({repr(token.lexema)})"
        )

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.current = 0

    def at_end(self):
        return self.current >= len(self.tokens) or self.peek().tipo == "EOF"

    def peek(self):
        if self.current >= len(self.tokens):
            if self.tokens:
                return self.tokens[-1]
            return Token("EOF", "", 1, 1)
        return self.tokens[self.current]

    def advance(self):
        token = self.peek()
        if not self.at_end():
            self.current += 1
        return token

    def check(self, tipo):
        if self.at_end():
            return tipo == "EOF"
        return self.peek().tipo == tipo

    def match(self, *tipos):
        for tipo in tipos:
            if self.check(tipo):
                self.advance()
                return True
        return False

    def expect(self, tipo, mensagem):
        if self.check(tipo):
            return self.advance()
        token_atual = self.peek()
        raise ParserError(token_atual, mensagem)
```

Comando Git:
```bash
git pull origin MinilagAtiividade2
git add minilang/parser.py
git commit -m "iniciar parser com cursor e metodos base"
git push origin MinilagAtiividade2
```

Pergunta do professor: *Qual a diferença entre match e expect?*  
Resposta: *O match é opcional: se o token bater com o tipo esperado, avança e retorna True, senão retorna False sem dar erro. O expect é obrigatório: se não for o token esperado, dispara ParserError na hora.*

---

## 3. Kauã (Fator e Termo)
> **Status:** Já commitado na branch `MinilagAtiividade2`!

**Arquivo:** `minilang/parser.py` (dentro da classe `Parser`)

Código:
```python
    def fator(self):
        if self.check("INT_LITERAL"):
            token = self.advance()
            return Inteiro(int(token.lexema))

        if self.check("IDENT"):
            token = self.advance()
            return Variavel(token.lexema)

        if self.check("LPAREN"):
            self.advance()
            expr = self.expressao()
            self.expect("RPAREN", "Esperado ')' após expressão")
            return expr

        token_atual = self.peek()
        raise ParserError(token_atual, "Esperado número, identificador ou '('")

    def termo(self):
        no = self.fator()
        while self.check("STAR") or self.check("SLASH"):
            op_token = self.advance()
            op = "*" if op_token.tipo == "STAR" else "/"
            direita = self.fator()
            no = Binaria(op, no, direita)
        return no
```

Comando Git:
```bash
git add minilang/parser.py
git commit -m "feat(parser): adicionar regras fator e termo com precedencia para * e /"
```

Pergunta do professor: *Como garantimos que multiplicação e divisão têm prioridade sobre soma e subtração?*  
Resposta: *Porque expressao chama primeiro o termo, e termo chama o fator. Como o termo resolve e agrupa todas as multiplicações antes de devolver o nó para expressao, as contas de vezes/divisão ficam mais abaixo na árvore e são calculadas antes.*

---

## 4. Luan (Expressão e Associatividade)
**Arquivo:** `minilang/parser.py` (adicionar dentro da classe `Parser`)

Código:
```python
    def expressao(self):
        no = self.termo()
        while self.check("PLUS") or self.check("MINUS"):
            op_token = self.advance()
            op = "+" if op_token.tipo == "PLUS" else "-"
            direita = self.termo()
            no = Binaria(op, no, direita)
        return no
```

Comando Git:
```bash
git pull origin MinilagAtiividade2
git add minilang/parser.py
git commit -m "adicionar regra de expressao com associatividade a esquerda"
git push origin MinilagAtiividade2
```

Pergunta do professor: *Por que a associatividade à esquerda usa while e não recursão?*  
Resposta: *Porque a recursão agruparia da direita para a esquerda (`10 - (3 - 2) = 9`). O while faz o resultado anterior ser o filho esquerdo do novo operador (`((10 - 3) - 2) = 5`), respeitando a ordem matemática.*

---

## 5. Vinicius (Comandos e Programa)
**Arquivo:** `minilang/parser.py` (adicionar dentro da classe `Parser`)

Código:
```python
    def declaracao(self):
        self.expect("KW_INT", "Esperado 'int'")
        ident_tok = self.expect("IDENT", "Esperado identificador")
        self.expect("SEMICOLON", "Esperado ';' após declaração")
        return Declaracao(ident_tok.lexema)

    def atribuicao(self):
        ident_tok = self.expect("IDENT", "Esperado identificador")
        self.expect("ASSIGN", "Esperado '=' após identificador")
        expr = self.expressao()
        self.expect("SEMICOLON", "Esperado ';' após atribuição")
        return Atribuicao(ident_tok.lexema, expr)

    def saida(self):
        self.expect("KW_PRINT", "Esperado 'print'")
        self.expect("LPAREN", "Esperado '(' após 'print'")
        expr = self.expressao()
        self.expect("RPAREN", "Esperado ')' após expressão")
        self.expect("SEMICOLON", "Esperado ';' após comando print")
        return Saida(expr)

    def item(self):
        if self.check("KW_INT"):
            return self.declaracao()
        elif self.check("KW_PRINT"):
            return self.saida()
        elif self.check("IDENT"):
            return self.atribuicao()
        token = self.peek()
        raise ParserError(token, "Comando inválido. Esperado 'int', 'print' ou atribuição")

    def lista_itens(self):
        comandos = []
        while not self.check("EOF") and not self.at_end():
            comandos.append(self.item())
        return comandos

    def programa(self):
        comandos = self.lista_itens()
        self.expect("EOF", "Código extra após o fim do programa")
        return Programa(comandos)
```

Comando Git:
```bash
git pull origin MinilagAtiividade2
git add minilang/parser.py
git commit -m "implementar declaracao, atribuicao, saida e programa"
git push origin MinilagAtiividade2
```

Pergunta do professor: *Como item() sabe qual comando rodar sem backtracking?*  
Resposta: *Porque a gramática é LL(1): olhando só o primeiro token, se for `int` é declaração, se for `print` é saída e se for identificador é atribuição. Qualquer outro token já é erro direto.*

---

## 6. Matheus (CLI e Diagnósticos)
**Arquivo:** `main.py`

Código:
```python
import sys
from minilang.lexer import Lexer
from minilang.parser import Parser, ParserError
from minilang.ast import formatar_ast

def main():
    if len(sys.argv) < 2:
        print("Uso: python main.py <caminho_do_arquivo.min>")
        return 1

    caminho = sys.argv[1]
    try:
        with open(caminho, encoding="utf-8") as f:
            source = f.read()
    except FileNotFoundError:
        print(f"Erro: Arquivo '{caminho}' não encontrado.")
        return 1

    lexer = Lexer(source)
    tokens, diagnostics = lexer.scan_tokens()

    if diagnostics:
        for d in diagnostics:
            print(f"Erro léxico para {d.simbolo} em {d.linha}:{d.coluna} - {d.mensagem}")
        return 1

    try:
        parser = Parser(tokens)
        ast = parser.programa()
        print("--- AST PRODUZIDA ---")
        print(formatar_ast(ast))
        print("---------------------")
        print("Análise sintática concluída com sucesso!")
        return 0
    except ParserError as erro:
        print(f"Erro sintático em {erro.token.linha}:{erro.token.coluna} - {erro.mensagem}")
        print(f"Token encontrado: {erro.token.tipo}({repr(erro.token.lexema)})")
        return 1

if __name__ == "__main__":
    sys.exit(main())
```

Comando Git:
```bash
git pull origin MinilagAtiividade2
git add main.py
git commit -m "integrar lexer, parser e ast na main com fail-fast"
git push origin MinilagAtiividade2
```

Pergunta do professor: *O que acontece no parser quando passamos `print(2 + );`?*  
Resposta: *O parser lê print, (, 2 e +. Ao tentar ler o próximo valor da soma, ele encontra o ')' em vez de número ou variável. Ele dispara ParserError na linha 1 coluna 11 e encerra na hora no primeiro erro (fail-fast).*

---

## 7. Thiagão (Testes e Exemplos)
**Arquivos:** `tests/test_parser.py` e arquivos em `examples/*.min`

Comando Git:
```bash
git pull origin MinilagAtiividade2
git add tests/test_parser.py examples/*.min
git commit -m "adicionar bateria de testes sintaticos e arquivos de exemplo"
git push origin MinilagAtiividade2
```

Pergunta do professor: *Como você testou a associatividade à esquerda nos testes?*  
Resposta: *No teste da expressão `print(10 - 3 - 2);`, checamos que o nó raiz é o segundo operador `-`, e seu filho esquerdo é a operação `(10 - 3)`. Isso prova o agrupamento correto.*

---

## 🧪 Como testar tudo no terminal:
```bash
# Rodar todos os 21 testes
python3 -m unittest discover -s tests -v

# Testar programa completo do Slide 2
python3 main.py examples/programa_slide2.min

# Testar erro do Slide 6
python3 main.py examples/erro_sintatico.min
```
