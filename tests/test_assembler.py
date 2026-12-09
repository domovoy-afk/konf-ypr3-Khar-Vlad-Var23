"""Проверки разбора исходного текста."""

import unittest
from pathlib import Path

from src.assembler import format_fields, parse_program

EXAMPLES = Path(__file__).resolve().parents[1] / "examples"


class AssemblerTests(unittest.TestCase):
    """Разбор эталонного примера, синтаксиса и ошибок."""

    def test_specification_fields(self):
        """Каждая команда даёт поля, указанные в задании."""
        source = (EXAMPLES / "spec.asm").read_text(encoding="utf-8")
        fields = list(map(format_fields, parse_program(source)))
        expected = ["A=2, B=262", "A=4", "A=6, B=349", "A=7, B=926"]
        self.assertEqual(fields, expected)

    def test_comments_and_number_bases(self):
        """Пробелы, регистр мнемоник, комментарии и системы счисления."""
        source = "\n  ldi 0x106 ; число\nSTORE 0b101\nLDI 070"
        fields = list(map(format_fields, parse_program(source)))
        self.assertEqual(fields, ["A=2, B=262", "A=6, B=5", "A=2, B=70"])

    def test_invalid_source(self):
        """Ошибки синтаксиса и диапазона указывают строку исходника."""
        errors = (
            "JUMP 2", "LOAD 0", "STORE", "OR 1 2", "LDI -1", "LDI 512",
            "STORE 524288", "OR 0xZ",
        )
        for line in errors:
            with self.subTest(line=line), self.assertRaisesRegex(
                ValueError, "строка 2"
            ):
                parse_program("\n" + line)
