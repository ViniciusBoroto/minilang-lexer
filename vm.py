# Uso: python vm.py programa.bc
import sys
from minilang.bytecode import carregar
from minilang.vm import VM, ErroExecucao


def main():
    if len(sys.argv) != 2:
        print("Uso: python vm.py programa.bc")
        return 2
    try:
        VM(carregar(sys.argv[1])).executar()
    except ErroExecucao as e:
        print(f"erro de execucao {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
