"""Кодирование команд в трёхбайтовые слова."""

WORD_BYTES = 3
OPCODE_BITS = 3


def encode_program(program):
    """Собрать последовательность слов в порядке little-endian."""
    code = bytearray()
    for instruction in program:
        operand = instruction.operand or 0
        word = instruction.opcode | (operand << OPCODE_BITS)
        code.extend(word.to_bytes(WORD_BYTES, "little"))
    return bytes(code)


def format_bytes(code):
    """Вернуть по одной строке с байтами на команду."""
    lines = []
    for offset in range(0, len(code), WORD_BYTES):
        word = code[offset:offset + WORD_BYTES]
        lines.append(", ".join(f"0x{byte:02X}" for byte in word))
    return "\n".join(lines)
