# Uso: python compilador.py programa.min -o programa.bc [--etapas]
import os
import sys
from minilang.compilacao import compilar, mostrar_etapas
from minilang.bytecode import salvar


def main():
    args = sys.argv[1:]
    etapas = "--etapas" in args
    if etapas:
        args.remove("--etapas")
    if len(args) != 3 or args[1] != "-o":
        print("Uso: python compilador.py programa.min -o programa.bc [--etapas]")
        return 2
    entrada, saida = args[0], args[2]

    with open(entrada, encoding="utf-8") as f:
        c = compilar(f.read())

    if etapas:
        mostrar_etapas(c)

    if not c.ok():
        for fase, msg in c.erros:
            print(f"erro {fase} {msg}", file=sys.stderr)
        # nao deixa um bytecode antigo no lugar
        if os.path.exists(saida):
            os.remove(saida)
        print("compilacao falhou", file=sys.stderr)
        return 1

    salvar(c.bytecode, saida)
    print(f"bytecode salvo em {saida}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
