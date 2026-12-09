"""Check the lesson's two execution paths with a CPython Pin stub."""
import io
import sys
import traceback
from contextlib import redirect_stdout
from pathlib import Path
from types import ModuleType
from unittest.mock import patch


def run(source):
    events = []
    output = io.StringIO()
    machine = ModuleType("machine")

    class Pin:
        OUT = object()

        def __init__(self, pin, mode):
            assert mode is self.OUT
            events.append(("output pin", pin))

        def value(self, value):
            events.append(("write", value))

    def log(message):
        print(message)
        events.append(("print", message))

    machine.Pin = Pin
    error = None
    with patch.dict(sys.modules, {"machine": machine}), redirect_stdout(output):
        try:
            exec(compile(source, "main.py", "exec"), {"print": log})
        except NameError as exc:
            error = (exc.name, traceback.extract_tb(exc.__traceback__)[-1].lineno)
    return output.getvalue().splitlines(), events, error


if __name__ == "__main__":
    source = Path(__file__).with_name("main.py").read_text(encoding="utf-8")
    assert source.splitlines()[4] == "led.value(1)"
    assert run(source) == (
        ["START", "LOG"],
        [("print", "START"), ("output pin", 25), ("write", 1), ("print", "LOG")],
        None,
    )
    typo = source.replace("led.value(1)", "ledd.value(1)", 1)
    assert run(typo) == (
        ["START"],
        [("print", "START"), ("output pin", 25)],
        ("ledd", 5),
    )
    print("PASS: START -> GP25 output -> value(1) -> LOG; typo -> NameError on line 5")
