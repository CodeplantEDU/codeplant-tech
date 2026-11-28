import json
import re
import sys
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from types import ModuleType, SimpleNamespace
from unittest.mock import patch

HERE = Path(__file__).resolve().parent


class ExampleTests(unittest.TestCase):
    def setUp(self):
        self.addresses = [0x29]
        self.calls = []
        self.delays = []
        self.sensor = SimpleNamespace(range=300)
        machine = ModuleType('machine')
        machine.I2C = self.i2c
        machine.Pin = lambda number: number
        time = ModuleType('time')
        time.sleep_ms = self.delays.append
        driver = ModuleType('vl53l0x')
        driver.VL53L0X = self.driver
        self.code = (HERE / 'main.py').read_text(encoding='utf-8')
        self.api = {'__name__': 'example'}
        with patch.dict(sys.modules, machine=machine, time=time, vl53l0x=driver):
            exec(compile(self.code, 'main.py', 'exec'), self.api)

    def i2c(self, bus, **options):
        self.calls.append((bus, options))
        return SimpleNamespace(scan=lambda: self.addresses)

    def driver(self, bus, **options):
        self.calls.append(options)
        return self.sensor

    def test_sample_boundaries(self):
        for value, expected in [(0, None), (49, None), (50, 50), (300, 300),
                                (1000, 1000), (1001, None), (8190, None)]:
            self.sensor.range = value
            self.assertEqual(self.api['sample'](self.sensor), expected)

    def test_startup_and_missing_address(self):
        stream = StringIO()
        with redirect_stdout(stream):
            self.assertIs(self.api['open_sensor'](), self.sensor)
            self.addresses = [0x76]
            with self.assertRaisesRegex(OSError, '0x29'):
                self.api['open_sensor']()
        self.assertEqual(self.calls[:2], [
            (0, {'sda': 4, 'scl': 5, 'freq': 100000}),
            {'address': 0x29, 'io_timeout_ms': 1000},
        ])
        self.assertEqual(self.delays, [100, 100])
        self.assertEqual(len(self.calls), 3)
        self.assertIn("['0x29']", stream.getvalue())
        self.assertEqual(self.sensor.measurement_timing_budget, 33000)

    def test_timeout_propagates(self):
        class TimedOut:
            @property
            def range(self):
                raise RuntimeError('range timeout')

        with self.assertRaisesRegex(RuntimeError, 'range timeout'):
            self.api['sample'](TimedOut())

    def test_diagram_and_readme(self):
        diagram = json.loads((HERE / 'diagram.json').read_text(encoding='utf-8'))
        expected = {('pico:3V3', 'tof:VIN'), ('pico:GND', 'tof:GND'),
                    ('pico:GP4', 'tof:SDA'), ('pico:GP5', 'tof:SCL')}
        self.assertEqual({tuple(c[:2]) for c in diagram['connections']}, expected)
        self.assertEqual(diagram['parts'][0]['physicalPins'],
                         {'3V3': 36, 'GND': 8, 'GP4': 6, 'GP5': 7})
        svg = (HERE / 'circuit_preview.html').read_text(encoding='utf-8')
        self.assertEqual(set(re.findall(r'data-net="([^ ]+) ([^"]+)"', svg)), expected)
        readme = (HERE / 'README.md').read_text(encoding='utf-8')
        self.assertEqual(readme.split('```python\n', 1)[1].split('\n```', 1)[0],
                         self.code.strip())


if __name__ == '__main__':
    unittest.main()
