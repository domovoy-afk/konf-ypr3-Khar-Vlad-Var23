"""Проверки представления УВМ на уровне байтов."""

import unittest
from pathlib import Path

from src.assembler import parse_program
from src.machine_code import encode_program, format_bytes

EXAMPLES = Path(__file__).resolve().parents[1] / "examples"


class MachineCodeTests(unittest.TestCase):
    """Эталонные и граничные слова команд."""

    def test_specification_bytes(self):
        """Проверить все четыре команды из варианта 23."""
        source = (EXAMPLES / "spec.asm").read_text(encoding="utf-8")
        code = encode_program(parse_program(source))
        expected = ("0x32, 0x08, 0x00", "0x04, 0x00, 0x00",
                    "0xEE, 0x0A, 0x00", "0xF7, 0x1C, 0x00")
        expected_bytes = bytes.fromhex("32 08 00 04 00 00 EE 0A 00 F7 1C 00")
        self.assertEqual(code, expected_bytes)
        self.assertEqual(format_bytes(code).splitlines(), list(expected))

    def test_maximum_operands(self):
        """Проверить биты старшего байта и нули в резерве."""
        code = encode_program(parse_program("LDI 511\nSTORE 524287"))
        self.assertEqual(code, bytes.fromhex("FA 0F 00 FE FF 3F"))
