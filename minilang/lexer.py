from .tokens import Token, Diagnostic

LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz_"
DIGITS = "0123456789"
KEYWORDS = {
    "int": "KW_INT",
    "print": "KW_PRINT",
    "if": "KW_IF",
    "else": "KW_ELSE",
    "while": "KW_WHILE",
    "for": "KW_FOR",
}
SINGLE = {
    "+": "PLUS",
    "-": "MINUS",
    "*": "STAR",
    "(": "LPAREN",
    ")": "RPAREN",
    "{": "LBRACE",
    "}": "RBRACE",
    ";": "SEMICOLON",
}


def _is_letter(ch):
    return len(ch) == 1 and ch in LETTERS


def _is_digit(ch):
    return len(ch) == 1 and ch in DIGITS


class Lexer:
    def __init__(self, source):
        source = source.replace("\r\n", "\n")
        self.source = source
        self.start = 0
        self.current = 0
        self.line = 1
        self.column = 1
        self.start_line = 1
        self.start_column = 1
        self.tokens = []
        self.diagnostics = []

    def at_end(self):
        return self.current >= len(self.source)

    def peek(self):
        if self.at_end():
            return ""
        return self.source[self.current]

    def peek_next(self):
        if self.current + 1 >= len(self.source):
            return ""
        return self.source[self.current + 1]

    def advance(self):
        ch = self.source[self.current]
        self.current += 1
        if ch == "\n" or ch == "\r":
            self.line += 1
            self.column = 1
        else:
            self.column += 1
        return ch

    def match(self, expected):
        if self.at_end():
            return False
        if self.source[self.current] != expected:
            return False
        self.advance()
        return True

    def add_token(self, tipo):
        lexema = self.source[self.start : self.current]
        self.tokens.append(Token(tipo, lexema, self.start_line, self.start_column))

    def report_invalid_character(self, ch):
        self.diagnostics.append(
            Diagnostic(
                ch,
                self.start_line,
                self.start_column,
                "Símbolo inválido: " + repr(ch),
            )
        )

    def identifier(self):
        while _is_letter(self.peek()) or _is_digit(self.peek()):
            self.advance()
        lexema = self.source[self.start : self.current]
        if lexema in KEYWORDS:
            tipo = KEYWORDS[lexema]
        else:
            tipo = "IDENT"
        self.add_token(tipo)

    def number(self):
        while _is_digit(self.peek()):
            self.advance()
        self.add_token("INT_LITERAL")

    def line_comment(self):
        while not self.at_end() and self.peek() != "\n" and self.peek() != "\r":
            self.advance()

    def scan_token(self):
        if self.peek() == "/" and self.peek_next() == "/":
            self.advance()
            self.advance()
            self.line_comment()
            return
        c = self.advance()
        if _is_letter(c):
            self.identifier()
        elif _is_digit(c):
            self.number()
        elif c == "/":
            self.add_token("SLASH")
        elif c == "=":
            if self.match("="):
                self.add_token("EQUAL_EQUAL")
            else:
                self.add_token("ASSIGN")
        elif c == "!":
            if self.match("="):
                self.add_token("BANG_EQUAL")
            else:
                self.report_invalid_character(c)
        elif c == "<":
            if self.match("="):
                self.add_token("LESS_EQUAL")
            else:
                self.add_token("LESS")
        elif c == ">":
            if self.match("="):
                self.add_token("GREATER_EQUAL")
            else:
                self.add_token("GREATER")
        elif c in SINGLE:
            self.add_token(SINGLE[c])
        elif c == " " or c == "\t" or c == "\n" or c == "\r":
            while (
                self.peek() == " "
                or self.peek() == "\t"
                or self.peek() == "\n"
                or self.peek() == "\r"
            ):
                self.advance()
        else:
            self.report_invalid_character(c)

    def scan_tokens(self):
        while not self.at_end():
            self.start = self.current
            self.start_line = self.line
            self.start_column = self.column
            self.scan_token()
        self.tokens.append(Token("EOF", "", self.line, self.column))
        return self.tokens, self.diagnostics
