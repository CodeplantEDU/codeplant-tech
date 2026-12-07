import importlib.util
import math
import sys
from pathlib import Path
from types import ModuleType

# Import the actual program on a PC without starting its Pico loop.
for name, attributes in {
    "machine": {"ADC": object, "Pin": object},
    "time": {"sleep_ms": lambda ms: None},
}.items():
    module = ModuleType(name)
    module.__dict__.update(attributes)
    sys.modules[name] = module

spec = importlib.util.spec_from_file_location("pico_example", Path(__file__).with_name("main.py"))
program = importlib.util.module_from_spec(spec)
spec.loader.exec_module(program)


class SyntheticADC:
    def __init__(self, values):
        self.values = iter(values)

    def read_u16(self):
        return next(self.values)


for expected in (0.0, 3.0, 3.15):
    raw = round(expected / 3.3 * 65535)
    node_v, vbus_v = program.read_voltages(SyntheticADC([raw] * 16))
    assert math.isclose(node_v, expected, abs_tol=0.00003)
    assert math.isclose(vbus_v, expected * 5 / 3, abs_tol=0.00005)

node_v, vbus_v = program.read_voltages(SyntheticADC([0, 65535] * 8))
assert math.isclose(node_v, 1.65)
assert math.isclose(vbus_v, 2.75)
print("PASS: three fixed ADC responses and one alternating response (synthetic)")
