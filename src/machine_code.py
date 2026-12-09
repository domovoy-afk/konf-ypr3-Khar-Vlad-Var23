"""Кодирование и чтение трёхбайтовых машинных команд."""

from .isa import BY_MNEMONIC, make_instruction

WORD_BYTES = 3
OPCODE_BITS = 3
OPCODE_MASK = (1 << OPCODE_BITS) - 1
BY_OPCODE = {spec.opcode: spec for spec in BY_MNEMONIC.values()}


def encode_program(program):
    """Собрать последовательность слов в порядке little-endian."""
    code = bytearray()
    for instruction in program:
        operand = instruction.operand or 0
        word = instruction.opcode | (operand << OPCODE_BITS)
        code.extend(word.to_bytes(WORD_BYTES, "little"))
    return bytes(code)


def decode_word(data):
    """Извлечь поля A и B и проверить код операции и резервные биты."""
    if len(data) != WORD_BYTES:
        raise ValueError("неполная команда")
    word = int.from_bytes(data, "little")
    opcode = word & OPCODE_MASK
    spec = BY_OPCODE.get(opcode)
    if spec is None:
        raise ValueError(f"неизвестный код операции A={opcode}")
    operand = word >> OPCODE_BITS
    if not spec.operand_bits and not operand:
        operand = None
    return make_instruction(spec, operand)


def format_bytes(code):
    """Вернуть по одной строке с байтами на команду."""
    lines = []
    for offset in range(0, len(code), WORD_BYTES):
        word = code[offset:offset + WORD_BYTES]
        lines.append(", ".join(f"0x{byte:02X}" for byte in word))
    return "\n".join(lines)
