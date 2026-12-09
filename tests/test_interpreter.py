"""Проверки выполнения двоичных программ."""

import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from src.assembler import parse_program
from src.interpreter import execute, write_dump
from src.machine_code import encode_program

EXAMPLES = Path(__file__).resolve().parents[1] / "examples"


def execute_example(name):
    """Прочитать, собрать и выполнить пример."""
    source = (EXAMPLES / name).read_text(encoding="utf-8")
    return execute(encode_program(parse_program(source)))


class InterpreterTests(unittest.TestCase):
    """Функциональные проверки памяти и диагностики."""

    def test_copy_array(self):
        """Копия совпадает с исходным массивом."""
        memory = execute_example("copy.asm")
        values = (5, 0, 511)
        self.assertEqual(tuple(memory[i] for i in range(10, 13)), values)
        self.assertEqual(tuple(memory[i] for i in range(20, 23)), values)

    def test_default_value_and_high_address(self):
        """Пустая ячейка даёт ноль, максимальный адрес доступен."""
        source = "LDI 120\nLOAD\nSTORE 0\nLDI 511\nSTORE 524287"
        memory = execute(encode_program(parse_program(source)))
        self.assertEqual(memory, {0: 0, 524287: 511})

    def test_csv(self):
        """Дамп содержит обе границы и нули в незаписанных ячейках."""
        with TemporaryDirectory() as directory:
            path = Path(directory) / "dump.csv"
            write_dump(path, {2: 511}, 1, 2)
            self.assertEqual(path.read_bytes(), b"address,value\n1,0\n2,511\n")

    def test_invalid_range(self):
        """Диапазон должен быть упорядочен и лежать внутри памяти."""
        with TemporaryDirectory() as directory:
            path = Path(directory) / "dump.csv"
            for start, end in ((-1, 0), (2, 1), (0, 524288)):
                with self.subTest(start=start, end=end):
                    with self.assertRaisesRegex(ValueError, "диапазон"):
                        write_dump(path, {}, start, end)
            self.assertFalse(path.exists())

    def test_invalid_code(self):
        """Диагностика указывает смещение повреждённой команды."""
        errors = ("04 00 00 02", "04 00 00 01 00 00", "04 00 00 04 01 00",
                  "04 00 00 02 10 00", "04 00 00 06 00 40")
        for code in errors:
            with self.subTest(code=code):
                with self.assertRaisesRegex(ValueError, "смещение 3"):
                    execute(bytes.fromhex(code))
