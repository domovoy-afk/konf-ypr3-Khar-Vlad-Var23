"""Интерфейс командной строки ассемблера."""

import argparse
from pathlib import Path

from .assembler import parse_program
from .machine_code import encode_program, format_bytes


def assemble(args):
    """Прочитать исходник, записать код и вывести размер файла."""
    source = args.source.read_text(encoding="utf-8-sig")
    code = encode_program(parse_program(source))
    size = args.output.write_bytes(code)
    print(f"Размер двоичного файла: {size} байт")
    if args.test and code:
        print(format_bytes(code))


def main():
    """Разобрать аргументы и выполнить команду."""
    parser = argparse.ArgumentParser(prog="uvm")
    commands = parser.add_subparsers(dest="command", required=True)
    assembler = commands.add_parser("assemble", help="собрать исходник")
    assembler.add_argument("source", type=Path)
    assembler.add_argument("output", type=Path)
    assembler.add_argument("--test", action="store_true")
    args = parser.parse_args()
    try:
        assemble(args)
    except (ValueError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
