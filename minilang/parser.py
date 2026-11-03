from .tokens import Token
from .ast import (
    Atribuicao,
    Binaria,
    Bloco,
    Declaracao,
    Enquanto,
    Inteiro,
    Para,
    Programa,
    Saida,
    Se,
    Variavel,
)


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

    def peek_next(self):
        if self.current + 1 >= len(self.tokens):
            if self.tokens:
                return self.tokens[-1]
            return Token("EOF", "", 1, 1)
        return self.tokens[self.current + 1]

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

    def expressao_simples(self):
        no = self.termo()
        while self.check("PLUS") or self.check("MINUS"):
            op_token = self.advance()
            op = "+" if op_token.tipo == "PLUS" else "-"
            direita = self.termo()
            no = Binaria(op, no, direita)
        return no

    def expressao(self):
        no = self.expressao_simples()
        relacionais = {
            "EQUAL_EQUAL": "==",
            "BANG_EQUAL": "!=",
            "LESS_EQUAL": "<=",
            "LESS": "<",
            "GREATER_EQUAL": ">=",
            "GREATER": ">",
        }
        while self.peek().tipo in relacionais:
            op_token = self.advance()
            op = relacionais[op_token.tipo]
            direita = self.expressao_simples()
            no = Binaria(op, no, direita)
        return no

    def declaracao(self):
        self.expect("KW_INT", "Esperado 'int'")
        ident_tok = self.expect("IDENT", "Esperado identificador")
        self.expect("SEMICOLON", "Esperado ';' após declaração")
        return Declaracao(ident_tok.lexema)

    def atribuicao_sem_ponto_virgula(self):
        ident_tok = self.expect("IDENT", "Esperado identificador")
        self.expect("ASSIGN", "Esperado '=' após identificador")
        expr = self.expressao()
        return Atribuicao(ident_tok.lexema, expr)

    def atribuicao(self):
        cmd = self.atribuicao_sem_ponto_virgula()
        self.expect("SEMICOLON", "Esperado ';' após atribuição")
        return cmd

    def saida(self):
        self.expect("KW_PRINT", "Esperado 'print'")
        self.expect("LPAREN", "Esperado '(' após 'print'")
        expr = self.expressao()
        self.expect("RPAREN", "Esperado ')' após expressão")
        self.expect("SEMICOLON", "Esperado ';' após comando print")
        return Saida(expr)

    def bloco(self):
        self.expect("LBRACE", "Esperado '{' para iniciar o bloco")
        comandos = []
        while not self.check("RBRACE") and not self.at_end():
            comandos.append(self.item())
        self.expect("RBRACE", "Esperado '}' para fechar o bloco")
        return Bloco(comandos)

    def corpo(self):
        if self.check("LBRACE"):
            return self.bloco()
        return self.item()

    def comando_if(self):
        self.expect("KW_IF", "Esperado 'if'")
        self.expect("LPAREN", "Esperado '(' após 'if'")
        condicao = self.expressao()
        self.expect("RPAREN", "Esperado ')' após a condição do if")
        entao = self.corpo()
        senao = None
        if self.match("KW_ELSE"):
            senao = self.corpo()
        return Se(condicao, entao, senao)

    def comando_while(self):
        self.expect("KW_WHILE", "Esperado 'while'")
        self.expect("LPAREN", "Esperado '(' após 'while'")
        condicao = self.expressao()
        self.expect("RPAREN", "Esperado ')' após a condição do while")
        corpo = self.corpo()
        return Enquanto(condicao, corpo)

    def comando_for(self):
        self.expect("KW_FOR", "Esperado 'for'")
        self.expect("LPAREN", "Esperado '(' após 'for'")

        inicializacao = None
        if self.check("KW_INT"):
            inicializacao = self.declaracao()
        elif self.check("IDENT"):
            inicializacao = self.atribuicao()
        elif self.match("SEMICOLON"):
            inicializacao = None
        else:
            token_atual = self.peek()
            raise ParserError(token_atual, "Esperado inicialização ou ';' no for")

        condicao = None
        if not self.check("SEMICOLON"):
            condicao = self.expressao()
        self.expect("SEMICOLON", "Esperado ';' após a condição do for")

        incremento = None
        if not self.check("RPAREN"):
            if self.check("IDENT") and self.peek_next().tipo == "ASSIGN":
                incremento = self.atribuicao_sem_ponto_virgula()
            else:
                incremento = self.expressao()
        self.expect("RPAREN", "Esperado ')' após o incremento do for")

        corpo = self.corpo()
        return Para(inicializacao, condicao, incremento, corpo)

    def item(self):
        if self.check("KW_INT"):
            return self.declaracao()
        elif self.check("KW_PRINT"):
            return self.saida()
        elif self.check("KW_IF"):
            return self.comando_if()
        elif self.check("KW_WHILE"):
            return self.comando_while()
        elif self.check("KW_FOR"):
            return self.comando_for()
        elif self.check("LBRACE"):
            return self.bloco()
        elif self.check("IDENT"):
            return self.atribuicao()

        token = self.peek()
        raise ParserError(
            token,
            "Comando inválido. Esperado 'int', 'print', 'if', 'while', 'for' ou atribuição",
        )

    def lista_itens(self):
        comandos = []
        while not self.check("EOF") and not self.at_end():
            comandos.append(self.item())
        return comandos

    def programa(self):
        comandos = self.lista_itens()
        self.expect("EOF", "Código extra após o fim do programa")
        return Programa(comandos)
