"""Выполнение команд УВМ и экспорт выбранного диапазона памяти."""

import csv

from .isa import ADDRESS_LIMIT, Opcode
from .machine_code import WORD_BYTES, decode_word


def execute(code):
    """Выполнить команды по порядку и вернуть разреженную память данных."""
    memory = {}
    accumulator = 0
    for offset in range(0, len(code), WORD_BYTES):
        try:
            instruction = decode_word(code[offset:offset + WORD_BYTES])
            accumulator = execute_instruction(instruction, accumulator, memory)
        except ValueError as error:
            raise ValueError(f"смещение {offset}: {error}") from error
    return memory


def execute_instruction(instruction, accumulator, memory):
    """Выполнить одну команду и вернуть новое значение аккумулятора."""
    match instruction.opcode:
        case Opcode.LDI:
            return instruction.operand
        case Opcode.LOAD:
            return memory.get(accumulator, 0)
        case Opcode.STORE:
            memory[instruction.operand] = accumulator
            return accumulator
        case Opcode.OR:
            return accumulator | memory.get(instruction.operand, 0)
    raise ValueError(f"неизвестная операция: {instruction.opcode}")


def write_dump(path, memory, start, end):
    """Записать CSV со значениями ячеек от start до end включительно."""
    if not 0 <= start <= end < ADDRESS_LIMIT:
        raise ValueError(f"допустимый диапазон адресов: 0…{ADDRESS_LIMIT - 1}")
    with path.open("w", encoding="utf-8", newline="") as output:
        writer = csv.writer(output, lineterminator="\n")
        writer.writerow(("address", "value"))
        writer.writerows(
            (address, memory.get(address, 0))
            for address in range(start, end + 1)
        )
