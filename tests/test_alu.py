"""Проверка команды побитового ИЛИ."""

import unittest
from pathlib import Path

from src.assembler import parse_program
from src.interpreter import execute
from src.machine_code import encode_program

EXAMPLES = Path(__file__).resolve().parents[1] / "examples"


class AluTests(unittest.TestCase):
    """Результат вычисления и сохранность операндов."""

    def test_bitwise_or(self):
        """OR меняет аккумулятор, оставляя ячейку операнда прежней."""
        source = (EXAMPLES / "or.asm").read_text(encoding="utf-8")
        memory = execute(encode_program(parse_program(source)))
        self.assertEqual(memory, {30: 48, 31: 58})

    def test_or_with_unwritten_cell(self):
        """Незаписанная ячейка даёт нулевой второй операнд."""
        source = "LDI 32\nOR 524287\nSTORE 1"
        memory = execute(encode_program(parse_program(source)))
        self.assertEqual(memory, {1: 32})
