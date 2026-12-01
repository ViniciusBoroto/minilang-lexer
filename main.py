# Compila e executa: python main.py programa.min [--etapas]
import sys
from minilang.compilacao import compilar, mostrar_etapas
from minilang.vm import VM, ErroExecucao


def main():
    args = sys.argv[1:]
    etapas = "--etapas" in args
    if etapas:
        args.remove("--etapas")
    if len(args) != 1:
        print("Uso: python main.py programa.min [--etapas]")
        return 2

    with open(args[0], encoding="utf-8") as f:
        c = compilar(f.read())

    if etapas:
        mostrar_etapas(c)
        print("\n--- SAIDA ---")

    if not c.ok():
        for fase, msg in c.erros:
            print(f"erro {fase} {msg}", file=sys.stderr)
        print("compilacao falhou, programa nao executado", file=sys.stderr)
        return 1

    # executa o bytecode desta compilacao
    try:
        VM(c.bytecode).executar()
    except ErroExecucao as e:
        print(f"erro de execucao {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
