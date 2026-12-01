import contextlib
import io
import json
import runpy
import sys
from pathlib import Path
from types import SimpleNamespace
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parent
calls = []
samples = iter([46000, 25000])


class EndOfSamples(Exception):
    pass


class MockADC:
    def __init__(self, pin):
        assert pin == 26

    def read_u16(self):
        try:
            return next(samples)
        except StopIteration:
            raise EndOfSamples from None


sys.modules["machine"] = SimpleNamespace(ADC=MockADC, Pin=lambda number: number)
time = sys.modules["time"]
try:
    time.sleep_ms = calls.append
    output = io.StringIO()
    with contextlib.redirect_stdout(output):
        try:
            runpy.run_path(str(root / "main.py"))
        except EndOfSamples:
            pass
finally:
    del time.sleep_ms

assert output.getvalue().splitlines() == ["raw: 46000", "raw: 25000"]
assert calls == [500, 500]
diagram = json.loads((root / "diagram.json").read_text(encoding="utf-8"))
assert diagram["parts"][0]["physicalPins"] == {"3V3(OUT)": 36, "AGND": 33, "GP26": 31}
assert [wire[:2] for wire in diagram["connections"]] == [
    ["pico:3V3(OUT)", "soil:VCC"],
    ["pico:AGND", "soil:GND"],
    ["soil:Signal", "pico:GP26"],
]
html = (root / "circuit_preview.html").read_text(encoding="utf-8")
svg = ET.fromstring(html[html.index("<svg"):html.index("</svg>") + 6])
pins = [int(p.attrib["data-pin"]) for p in svg.iter() if "data-pin" in p.attrib]
assert sorted(pins) == list(range(1, 41))
nodes = {p.get("id"): p for p in svg.iter() if p.get("id")}
for path in (p for p in svg.iter() if p.get("data-start")):
    coords = path.attrib["points"].split()
    for tag, actual in [("data-start", coords[0]), ("data-end", coords[-1])]:
        endpoint = nodes[path.attrib[tag]]
        assert actual == f'{endpoint.get("cx")},{endpoint.get("cy")}'
assert (root / "main.py").read_text(encoding="utf-8").strip() in (
    root / "README.md"
).read_text(encoding="utf-8")
print("PASS: synthetic ADC, Shell output, 500 ms interval, and diagram endpoints")
