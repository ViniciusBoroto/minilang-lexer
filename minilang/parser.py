from .tokens import Token
from .ast import (
    Atribuicao,
    Binaria,
    Bloco,
    Booleano,
    Declaracao,
    Enquanto,
    Inteiro,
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

    # ---------- expressoes (da menor para a maior precedencia) ----------

    def expressao(self):
        return self.ou()

    def ou(self):
        no = self.e()
        while self.check("OR"):
            op = self.advance()
            direita = self.e()
            no = Binaria("OR", no, direita, op.linha, op.coluna)
        return no

    def e(self):
        no = self.igualdade()
        while self.check("AND"):
            op = self.advance()
            direita = self.igualdade()
            no = Binaria("AND", no, direita, op.linha, op.coluna)
        return no

    # so uma igualdade por nivel: 1 == 1 == 1 da erro
    def igualdade(self):
        no = self.relacional()
        if self.check("EQUAL_EQUAL") or self.check("BANG_EQUAL"):
            op = self.advance()
            direita = self.relacional()
            no = Binaria(op.lexema, no, direita, op.linha, op.coluna)
        return no

    # so uma comparacao por nivel: 1 < 2 < 3 da erro
    def relacional(self):
        no = self.soma()
        if self.check("LESS") or self.check("LESS_EQUAL") or self.check("GREATER") or self.check("GREATER_EQUAL"):
            op = self.advance()
            direita = self.soma()
            no = Binaria(op.lexema, no, direita, op.linha, op.coluna)
        return no

    def soma(self):
        no = self.termo()
        while self.check("PLUS") or self.check("MINUS"):
            op = self.advance()
            direita = self.termo()
            no = Binaria(op.lexema, no, direita, op.linha, op.coluna)
        return no

    def termo(self):
        no = self.fator()
        while self.check("STAR") or self.check("SLASH"):
            op = self.advance()
            direita = self.fator()
            no = Binaria(op.lexema, no, direita, op.linha, op.coluna)
        return no

    def fator(self):
        token = self.peek()
        if self.check("INT_LITERAL"):
            self.advance()
            return Inteiro(int(token.lexema), token.linha, token.coluna)
        if self.check("BOOL_LITERAL"):
            self.advance()
            return Booleano(token.lexema == "true", token.linha, token.coluna)
        if self.check("IDENT"):
            self.advance()
            return Variavel(token.lexema, token.linha, token.coluna)
        if self.check("LPAREN"):
            self.advance()
            expr = self.expressao()
            self.expect("RPAREN", "Esperado ')' após expressão")
            return expr
        raise ParserError(token, "Esperado número, true, false, identificador ou '('")

    # ---------- comandos ----------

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
        token = self.expect("KW_PRINT", "Esperado 'print'")
        self.expect("LPAREN", "Esperado '(' após 'print'")
        expr = self.expressao()
        self.expect("RPAREN", "Esperado ')' após expressão")
        self.expect("SEMICOLON", "Esperado ';' após comando print")
        return Saida(expr, token.linha, token.coluna)

    def bloco(self):
        token = self.expect("LBRACE", "Esperado '{'")
        comandos = []
        while not self.check("RBRACE") and not self.at_end():
            comandos.append(self.item())
        self.expect("RBRACE", "Esperado '}' após bloco")
        return Bloco(comandos, token.linha, token.coluna)

    def condicao(self):
        self.expect("LPAREN", "Esperado '(' antes da condição")
        expr = self.expressao()
        self.expect("RPAREN", "Esperado ')' após a condição")
        return expr

    def se(self):
        token = self.expect("KW_IF", "Esperado 'if'")
        cond = self.condicao()
        entao = self.bloco()
        senao = None
        if self.match("KW_ELSE"):
            senao = self.bloco()
        return Se(cond, entao, senao, token.linha, token.coluna)

    def enquanto(self):
        token = self.expect("KW_WHILE", "Esperado 'while'")
        cond = self.condicao()
        corpo = self.bloco()
        return Enquanto(cond, corpo, token.linha, token.coluna)

    def item(self):
        if self.check("KW_INT") or self.check("KW_BOOL"):
            return self.declaracao()
        elif self.check("LBRACE"):
            return self.bloco()
        elif self.check("KW_PRINT"):
            return self.saida()
        elif self.check("KW_IF"):
            return self.se()
        elif self.check("KW_WHILE"):
            return self.enquanto()
        elif self.check("IDENT"):
            return self.atribuicao()
        token = self.peek()
        raise ParserError(token, "Comando inválido. Esperado declaração, atribuição, print, if, while ou '{'")

    def lista_itens(self):
        comandos = []
        while not self.check("EOF") and not self.at_end():
            comandos.append(self.item())
        return comandos

    def programa(self):
        comandos = self.lista_itens()
        self.expect("EOF", "Código extra após o fim do programa")
        return Programa(comandos)
