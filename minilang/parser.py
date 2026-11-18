from .tokens import Token
from .ast import (
    Atribuicao,
    Binaria,
    Bloco,
    Booleano,
    Declaracao,
    Inteiro,
    Programa,
    Saida,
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

        if self.check("KW_TRUE"):
            self.advance()
            return Booleano(True)

        if self.check("KW_FALSE"):
            self.advance()
            return Booleano(False)

        if self.check("IDENT"):
            token = self.advance()
            return Variavel(token.lexema, token.linha, token.coluna)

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
            no = Binaria(op, no, direita, op_token.linha, op_token.coluna)
        return no

    def declaracao(self):
        tipo_tok = self.advance()
        tipo = "int" if tipo_tok.tipo == "KW_INT" else "bool"
        ident_tok = self.expect("IDENT", "Esperado identificador")
        self.expect("SEMICOLON", "Esperado ';' após declaração")
        return Declaracao(ident_tok.lexema, tipo, ident_tok.linha, ident_tok.coluna)

    def atribuicao(self):
        ident_tok = self.expect("IDENT", "Esperado identificador")
        self.expect("ASSIGN", "Esperado '=' após identificador")
        expr = self.expressao()
        self.expect("SEMICOLON", "Esperado ';' após atribuição")
        return Atribuicao(ident_tok.lexema, expr, ident_tok.linha, ident_tok.coluna)

    def saida(self):
        self.expect("KW_PRINT", "Esperado 'print'")
        self.expect("LPAREN", "Esperado '(' após 'print'")
        expr = self.expressao()
        self.expect("RPAREN", "Esperado ')' após expressão")
        self.expect("SEMICOLON", "Esperado ';' após comando print")
        return Saida(expr)

    def bloco(self):
        token = self.expect("LBRACE", "Esperado '{'")
        comandos = []
        while not self.check("RBRACE") and not self.at_end():
            comandos.append(self.item())
        self.expect("RBRACE", "Esperado '}' após bloco")
        return Bloco(comandos, token.linha, token.coluna)

    def item(self):
        if self.check("KW_INT") or self.check("KW_BOOL"):
            return self.declaracao()
        elif self.check("LBRACE"):
            return self.bloco()
        elif self.check("KW_PRINT"):
            return self.saida()
        elif self.check("IDENT"):
            return self.atribuicao()
        token = self.peek()
        raise ParserError(token, "Comando inválido. Esperado 'int', 'bool', 'print', '{' ou atribuição")

    def lista_itens(self):
        comandos = []
        while not self.check("EOF") and not self.at_end():
            comandos.append(self.item())
        return comandos

    def programa(self):
        comandos = self.lista_itens()
        self.expect("EOF", "Código extra após o fim do programa")
        return Programa(comandos)

    def expressao(self):
        no = self.soma()
        if self.check("LESS") or self.check("GREATER") or self.check("EQUAL_EQUAL"):
            op_token = self.advance()
            direita = self.soma()
            no = Binaria(op_token.lexema, no, direita, op_token.linha, op_token.coluna)
        return no

    def soma(self):
        no = self.termo()
        while self.check("PLUS") or self.check("MINUS"):
            op_token = self.advance()
            op = "+" if op_token.tipo == "PLUS" else "-"
            direita = self.termo()
            no = Binaria(op, no, direita, op_token.linha, op_token.coluna)
        return no