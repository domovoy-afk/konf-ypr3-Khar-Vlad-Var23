"""Разбор исходного текста в последовательность полей A и B."""

import re

from .isa import BY_MNEMONIC, Instruction, make_instruction

NUMBER = re.compile(r"(?:[0-9]+|0[xX][0-9a-fA-F]+|0[bB][01]+)")


def parse_number(text):
    """Прочитать целое число в десятичном, шестнадцатеричном или двоичном виде."""
    if not NUMBER.fullmatch(text):
        raise ValueError(f"недопустимое целое число: {text!r}")
    if text.startswith(("0x", "0X", "0b", "0B")):
        return int(text, 0)
    return int(text, 10)


def parse_line(tokens):
    """Проверить мнемонику и операнд, затем вернуть команду."""
    mnemonic, *arguments = tokens
    spec = BY_MNEMONIC.get(mnemonic.upper())
    if spec is None:
        raise ValueError(f"неизвестная команда: {mnemonic!r}")
    if len(arguments) != bool(spec.operand_bits):
        raise ValueError(f"{spec.mnemonic}: неверное число операндов")
    operand = parse_number(arguments[0]) if arguments else None
    return make_instruction(spec, operand)


def parse_program(source):
    """Разобрать программу, указав номер строки при ошибке."""
    program = []
    for number, line in enumerate(source.splitlines(), start=1):
        tokens = line.partition(";")[0].split()
        if tokens:
            try:
                program.append(parse_line(tokens))
            except ValueError as error:
                raise ValueError(f"строка {number}: {error}") from error
    return program


def format_fields(instruction: Instruction):
    """Представить поля команды в формате примеров из спецификации."""
    fields = f"A={instruction.opcode}"
    if instruction.operand is not None:
        fields += f", B={instruction.operand}"
    return fields
