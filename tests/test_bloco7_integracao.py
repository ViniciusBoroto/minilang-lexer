import os
import subprocess
import sys
import tempfile
import unittest

from minilang.compilacao import compilar
from minilang.bytecode import salvar, carregar
from minilang.vm import VM, ErroExecucao

PASTA = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def rodar(fonte):
    c = compilar(fonte)
    assert c.ok(), c.erros
    saida = []
    VM(c.bytecode).executar(saida.append)
    return saida


# (programa, saida esperada)
VALIDOS = [
    ("print(2 + 3 * 4);", ["14"]),
    ("print((2 + 3) * 4);", ["20"]),
    ("print(10 - 3 - 2);", ["5"]),
    ("print((0 - 7) / 2);", ["-3"]),
    ("print(7 / (0 - 2));", ["-3"]),
    ("print(true OR false AND false);", ["true"]),
    ("print((true OR false) AND false);", ["false"]),
    ("print((1 < 2) == true);", ["true"]),
    ("print(1 < 2 == true);", ["true"]),
    ("print(1 != 2); print(3 <= 3); print(4 >= 5); print(2 > 1);", ["true", "true", "false", "true"]),
    ("int x; bool b; print(x); print(b);", ["0", "false"]),
    ("", []),
    ("// so comentario", []),
    ("{} { { } }", []),
    ("if (1 < 2) { print(1); } else { print(2); }", ["1"]),
    ("if (2 < 1) { print(1); } else { print(2); }", ["2"]),
    ("if (false) { print(1 / 0); }", []),
    ("int i; while (i < 0) { print(i); }", []),
    ("int i; while (i < 1) { print(i); i = i + 1; }", ["0"]),
    ("int i; while (i < 3) { print(i); i = i + 1; }", ["0", "1", "2"]),
    ("int x; x = 7; { print(x); bool x; x = true; print(x); } print(x);", ["7", "true", "7"]),
    ("int i; while (i < 2) { int k; k = k + 1; print(k); i = i + 1; }", ["1", "1"]),
    ("int n; bool ativo; n = 2; ativo = true;\nwhile (ativo AND (n > 0)) { print(n); n = n - 1; }\nprint(n == 0);",
     ["2", "1", "true"]),
    ("print(1); int x; x = 5; print(x);", ["1", "5"]),
    ("int ANDx; int trueValue; int iff; ANDx = 1; print(ANDx);", ["1"]),
    ("int x;\r\n\tx = 3;\r\nprint(x);", ["3"]),
]


@unittest.skip("bloco 7 ainda nao feito")
class TestesBloco7Integracao(unittest.TestCase):

    def test_programas_validos(self):
        for fonte, esperado in VALIDOS:
            with self.subTest(fonte=fonte):
                self.assertEqual(rodar(fonte), esperado)

    def test_divisao_por_zero(self):
        for fonte in ["print(1 / 0);", "print(false AND (1 / 0 > 0));"]:
            with self.subTest(fonte=fonte):
                with self.assertRaises(ErroExecucao) as erro:
                    rodar(fonte)
                self.assertIn("divisao por zero", str(erro.exception))

    def test_vm_le_arquivo_sozinha(self):
        c = compilar("int x; x = 4; print(x * 2);")
        with tempfile.TemporaryDirectory() as pasta:
            caminho = os.path.join(pasta, "p.bc")
            salvar(c.bytecode, caminho)
            saida = []
            VM(carregar(caminho)).executar(saida.append)
        self.assertEqual(saida, ["8"])

    def test_integracao_pela_linha_de_comando(self):
        with tempfile.TemporaryDirectory() as pasta:
            fonte = os.path.join(pasta, "p.min")
            bc = os.path.join(pasta, "p.bc")

            with open(fonte, "w") as f:
                f.write("print(1 + 1);")
            r = subprocess.run([sys.executable, "compilador.py", fonte, "-o", bc], cwd=PASTA, capture_output=True, text=True)
            self.assertEqual(r.returncode, 0)
            r = subprocess.run([sys.executable, "vm.py", bc], cwd=PASTA, capture_output=True, text=True)
            self.assertEqual(r.stdout, "2\n")

            # erro de compilacao: nao executa e nao deixa o bytecode antigo
            with open(fonte, "w") as f:
                f.write("print(y);")
            r = subprocess.run([sys.executable, "main.py", fonte], cwd=PASTA, capture_output=True, text=True)
            self.assertEqual(r.returncode, 1)
            self.assertEqual(r.stdout, "")
            r = subprocess.run([sys.executable, "compilador.py", fonte, "-o", bc], cwd=PASTA, capture_output=True, text=True)
            self.assertEqual(r.returncode, 1)
            self.assertFalse(os.path.exists(bc))


if __name__ == "__main__":
    unittest.main()
