"""Интерфейс командной строки ассемблера и интерпретатора."""

import argparse
from pathlib import Path

from .assembler import parse_program
from .interpreter import execute, write_dump
from .machine_code import encode_program, format_bytes


def assemble(args):
    """Прочитать исходник, записать код и вывести размер файла."""
    if args.source.resolve() == args.output.resolve():
        raise ValueError("исходник и выходной файл должны различаться")
    source = args.source.read_text(encoding="utf-8-sig")
    code = encode_program(parse_program(source))
    size = args.output.write_bytes(code)
    print(f"Размер двоичного файла: {size} байт")
    if args.test and code:
        print(format_bytes(code))


def run(args):
    """Выполнить машинный код и записать выбранные ячейки памяти."""
    if args.binary.resolve() == args.dump.resolve():
        raise ValueError("машинный код и файл дампа должны различаться")
    memory = execute(args.binary.read_bytes())
    write_dump(args.dump, memory, args.start, args.end)


def build_parser():
    """Описать команды, параметры и справку."""
    parser = argparse.ArgumentParser(prog="uvm")
    commands = parser.add_subparsers(dest="command", required=True)
    assembler = commands.add_parser("assemble", help="собрать исходник")
    assembler.add_argument("source", type=Path, help="исходный файл ASM")
    assembler.add_argument("output", type=Path, help="выходной двоичный файл")
    assembler.add_argument("--test", action="store_true", help="показать байты")
    assembler.set_defaults(handler=assemble)
    interpreter = commands.add_parser("run", help="выполнить машинный код")
    interpreter.add_argument("binary", type=Path, help="входной двоичный файл")
    interpreter.add_argument("dump", type=Path, help="выходной CSV-файл")
    interpreter.add_argument("start", type=int, help="первый адрес дампа")
    interpreter.add_argument("end", type=int, help="последний адрес дампа")
    interpreter.set_defaults(handler=run)
    return parser


def main():
    """Разобрать аргументы и выполнить команду."""
    parser = build_parser()
    args = parser.parse_args()
    try:
        args.handler(args)
    except (ValueError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
