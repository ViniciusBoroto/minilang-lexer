import sys
from minilang.lexer import Lexer

def main():
    if len(sys.argv) < 2:
        print("Uso: python main.py examples/programa.min")
        return 1
    path = sys.argv[1]
    with open(path, encoding="utf-8") as f:
        source = f.read()
    lexer = Lexer(source)
    tokens, diagnostics = lexer.scan_tokens()
    for t in tokens:
        print(t.tipo + " " + repr(t.lexema) + " " + str(t.linha) + ":" + str(t.coluna))
    for d in diagnostics:
        print("ERRO " + repr(d.simbolo) + " " + str(d.linha) + ":" + str(d.coluna) + " " + d.mensagem)
    return 0

if __name__ == "__main__":
    main()
