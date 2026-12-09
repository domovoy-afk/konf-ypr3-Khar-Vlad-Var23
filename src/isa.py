"""Описание системы команд УВМ варианта 23."""

from dataclasses import dataclass
from enum import IntEnum


class Opcode(IntEnum):
    """Коды операций из поля A."""

    LDI = 2
    LOAD = 4
    STORE = 6
    OR = 7


CONSTANT_BITS = 9
ADDRESS_BITS = 19
ADDRESS_LIMIT = 1 << ADDRESS_BITS


@dataclass(frozen=True)
class CommandSpec:
    """Мнемоника, код операции и ширина поля B."""

    mnemonic: str
    opcode: Opcode
    operand_bits: int


@dataclass(frozen=True)
class Instruction:
    """Поля A и B. Для команды LOAD поле B отсутствует."""

    opcode: Opcode
    operand: int | None = None


BY_MNEMONIC = {
    spec.mnemonic: spec
    for spec in (
        CommandSpec("LDI", Opcode.LDI, CONSTANT_BITS),
        CommandSpec("LOAD", Opcode.LOAD, 0),
        CommandSpec("STORE", Opcode.STORE, ADDRESS_BITS),
        CommandSpec("OR", Opcode.OR, ADDRESS_BITS),
    )
}


def make_instruction(spec, operand):
    """Проверить наличие операнда и его диапазон."""
    if not spec.operand_bits:
        if operand is not None:
            raise ValueError(f"{spec.mnemonic}: операнд отсутствует в команде")
    else:
        limit = 1 << spec.operand_bits
        if operand is None or operand not in range(limit):
            message = f"{spec.mnemonic}: допустимы числа от 0 до {limit - 1}"
            raise ValueError(message)
    return Instruction(spec.opcode, operand)
