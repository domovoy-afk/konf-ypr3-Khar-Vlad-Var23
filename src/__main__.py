"""Интерфейс командной строки ассемблера."""

import argparse
from pathlib import Path

from .assembler import format_fields, parse_program


def main():
    """Прочитать исходник и вывести поля команд в тестовом режиме."""
    parser = argparse.ArgumentParser(prog="uvm")
    commands = parser.add_subparsers(dest="command", required=True)
    assembler = commands.add_parser("assemble", help="разобрать исходник")
    assembler.add_argument("source", type=Path)
    assembler.add_argument("output", type=Path)
    assembler.add_argument("--test", action="store_true")
    args = parser.parse_args()
    try:
        program = parse_program(args.source.read_text(encoding="utf-8-sig"))
    except (ValueError, OSError) as error:
        parser.error(str(error))
    if args.test:
        print("\n".join(map(format_fields, program)))


if __name__ == "__main__":
    main()
