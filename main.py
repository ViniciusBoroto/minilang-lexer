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
