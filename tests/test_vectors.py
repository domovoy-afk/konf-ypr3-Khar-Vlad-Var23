"""Проверка трёх программ через CLI и их CSV-дампов."""

import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
FIRST_ADDRESS = 100
LAST_ADDRESS = 106
EXPECTED_VECTORS = (
    (70, 71, 70, 70, 70, 70, 511),
    (71, 78, 86, 102, 127, 198, 326),
    (255, 238, 87, 127, 510, 327, 78),
)


def run_cli(*args):
    """Вызвать тот же интерфейс, что используется при обычном запуске."""
    return subprocess.run(
        [sys.executable, "-X", "utf8", "-m", "src", *args],
        cwd=ROOT, check=True, capture_output=True, text=True, encoding="utf-8",
    )


class VectorTests(unittest.TestCase):
    """Запись результата поверх исходного вектора."""

    def test_three_vector_dumps(self):
        """Каждый CSV содержит семь ожидаемых значений по исходным адресам."""
        with TemporaryDirectory() as directory:
            binary = str(Path(directory) / "vector.bin")
            dump = Path(directory) / "vector.csv"
            for index, result in enumerate(EXPECTED_VECTORS, start=1):
                with self.subTest(example=index):
                    source = f"examples/vector_{index}.asm"
                    run_cli("assemble", source, binary)
                    run_cli("run", binary, str(dump),
                            str(FIRST_ADDRESS), str(LAST_ADDRESS))
                    expected = ["address,value"]
                    expected.extend(
                        f"{address},{value}"
                        for address, value in enumerate(result, FIRST_ADDRESS)
                    )
                    rows = dump.read_text(encoding="utf-8").splitlines()
                    self.assertEqual(rows, expected)
