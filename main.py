import sys
import glob
from minilang.lexer import Lexer
from minilang.parser import Parser, ParserError
from minilang.ast import formatar_ast
from minilang.semantico import Semantico, mostrar_tabelas


def executar_arquivo(caminho):
    try:
        with open(caminho, encoding="utf-8") as f:
            source = f.read()
    except FileNotFoundError:
        print(f"Erro: Arquivo '{caminho}' não encontrado.")
        return 1

    print(f"\n{'=' * 50}")
    print(f"Arquivo: {caminho}")
    print(f"Entrada:\n{source.strip()}\n")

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
    except ParserError as erro:
        print(f"Erro sintático em {erro.token.linha}:{erro.token.coluna} - {erro.mensagem}")
        print(f"Token encontrado: {erro.token.tipo}({repr(erro.token.lexema)})")
        return 1

    semantico = Semantico()
    erros = semantico.analisar(ast)

    print("\n--- TABELAS DE SIMBOLOS ---")
    print(mostrar_tabelas(semantico.escopos))

    print("\n--- AST ANOTADA ---")
    print(formatar_ast(ast))

    print("\n--- ERROS SEMANTICOS ---")
    if not erros:
        print("Nenhum erro.")
    for e in erros:
        print(e)
    return 0


def main():
    if len(sys.argv) < 2:
        print("Uso: python main.py <arquivo.min>  (ou: python main.py --todos)")
        return 1

    if sys.argv[1] == "--todos":
        arquivos = sorted(glob.glob("examples/*.min"))
        for arq in arquivos:
            executar_arquivo(arq)
        return 0

    for arq in sys.argv[1:]:
        executar_arquivo(arq)
    return 0


if __name__ == "__main__":
    sys.exit(main())
