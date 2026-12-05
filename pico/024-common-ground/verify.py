"""PC self-check for the actual sample script with synthetic GPIO readings."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from runpy import run_path
from types import ModuleType
from unittest.mock import patch

readings = iter((1, 0, 1, 0))
delays = []


class FakePin:
    IN = 0
    PULL_UP = 1

    def __init__(self, pin, mode, pull):
        assert (pin, mode, pull) == (14, self.IN, self.PULL_UP)

    def value(self):
        return next(readings)


machine = ModuleType("machine")
machine.Pin = FakePin
output = StringIO()
with patch.dict("sys.modules", {"machine": machine}), patch(
    "time.sleep_ms", delays.append, create=True
), redirect_stdout(output):
    try:
        run_path(str(Path(__file__).with_name("main.py")))
    except StopIteration:
        pass

assert output.getvalue().splitlines() == ["1", "0", "1", "0"]
assert delays == [250] * 4
print("PASS: GP14 input with pull-up, synthetic readings and sample interval")
