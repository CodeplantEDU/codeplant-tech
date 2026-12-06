"""Run on a PC with Python 3. The I2C bus is replaced with supplied responses."""

import contextlib
import io
from pathlib import Path
import runpy
import sys
from unittest.mock import Mock, patch

source = Path(__file__).with_name("main.py")
for replies, expected in (
    ([0x77], "I2C: ['0x77']"),
    ([0x76], "I2C: ['0x76']"),
    ([], "I2C: []"),
    ([0x3C, 0x77], "I2C: ['0x3c', '0x77']"),
):
    machine = Mock()
    machine.Pin.side_effect = lambda number: number
    machine.I2C.return_value.scan.return_value = replies
    output = io.StringIO()
    with patch.dict(sys.modules, {"machine": machine}), contextlib.redirect_stdout(output):
        runpy.run_path(str(source))
    machine.I2C.assert_called_once_with(0, sda=4, scl=5, freq=100_000)
    machine.I2C.return_value.scan.assert_called_once_with()
    assert output.getvalue().strip() == expected, output.getvalue()

print("PASS: I2C0 configuration and four synthetic response cases")
