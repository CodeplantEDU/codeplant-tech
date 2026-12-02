from contextlib import redirect_stdout
from io import StringIO
import json
from pathlib import Path
import runpy
import sys
from types import ModuleType
from unittest.mock import patch

root = Path(__file__).resolve().parent
samples = iter((43800, 9600))
states = iter((1, 0))
delays = []


class Pin:
    IN = "input"

    def __init__(self, number, mode=None):
        assert (number, mode) in {(26, None), (16, self.IN)}
        self.number = number

    def value(self):
        assert self.number == 16
        return next(states)


class ADC:
    def __init__(self, pin):
        assert pin.number == 26

    def read_u16(self):
        return next(samples)


class EndSamples(Exception):
    pass


def sleep_ms(delay):
    delays.append(delay)
    if len(delays) == 2:
        raise EndSamples


machine = ModuleType("machine")
machine.Pin, machine.ADC = Pin, ADC
time = ModuleType("time")
time.sleep_ms = sleep_ms
output = StringIO()
with patch.dict(sys.modules, {"machine": machine, "time": time}), redirect_stdout(output):
    try:
        runpy.run_path(str(root / "main.py"))
    except EndSamples:
        pass

assert output.getvalue().splitlines() == ["AO: 43800 DO: 1", "AO: 9600 DO: 0"]
assert delays == [500, 500]

diagram = json.loads((root / "diagram.json").read_text(encoding="utf-8"))
assert diagram["parts"][0]["physicalPins"] == {"3V3(OUT)": 36, "AGND": 33, "GP26": 31, "GP16": 21}
assert [tuple(wire[:2]) for wire in diagram["connections"]] == [
    ("pico:3V3(OUT)", "ldr:VCC"),
    ("pico:AGND", "ldr:GND"),
    ("ldr:AO", "pico:GP26"),
    ("ldr:DO", "pico:GP16"),
]
print("PASS: synthetic ADC and DO, pin setup, print output, interval, and wiring")
