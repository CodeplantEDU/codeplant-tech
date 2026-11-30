"""Host-side checks with synthetic OUT transitions and the pinned NEC decoder."""

from contextlib import redirect_stdout
from io import StringIO
import sys
from pathlib import Path
from types import ModuleType


class Pin:
    IN, IRQ_FALLING, IRQ_RISING = 0, 1, 2

    def __init__(self, number, mode):
        assert (number, mode) == (16, self.IN)

    def irq(self, handler=None, **_):
        self.handler = handler


class Timer:
    ONE_SHOT = 0

    def __init__(self, number):
        assert number == -1

    def init(self, period, mode, callback):
        assert (period, mode) == (80, self.ONE_SHOT)
        self.callback = callback

    def deinit(self):
        self.callback = None


machine = ModuleType("machine")
machine.Pin, machine.Timer = Pin, Timer
utime = ModuleType("utime")
clock = 0
period = 1 << 30
utime.ticks_us = lambda: clock % period
utime.ticks_diff = lambda a, b: (a - b + period // 2) % period - period // 2
sys.modules.update(machine=machine, utime=utime)
sys.modules["time"].sleep_ms = lambda _: None
sys.path.insert(0, str(Path(__file__).parent / "lib"))

from ir_rx.nec import NEC_8
from main import on_error, on_receive


def full_frame(*octets):
    return [9000, 4500] + [
        duration
        for octet in octets
        for bit in range(8)
        for duration in (560, 1690 if octet & (1 << bit) else 560)
    ] + [560]


def feed(pin, receiver, intervals):
    global clock
    clock += 110000
    pin.handler(pin)
    for duration in intervals:
        clock += duration
        pin.handler(pin)
    receiver.tim.callback(receiver.tim)


out = StringIO()
pin = Pin(16, Pin.IN)
receiver = NEC_8(pin, on_receive)
receiver.error_function(on_error)
try:
    with redirect_stdout(out):
        clock = period - 112000
        feed(pin, receiver, full_frame(0x10, 0xEF, 0xA2, 0x5D))
        feed(pin, receiver, [9000, 2250, 560])
        feed(pin, receiver, full_frame(0x10, 0xEF, 0xB1, 0x4E))
        feed(pin, receiver, full_frame(0x10, 0xEF, 0xB1, 0x00))
        feed(pin, receiver, full_frame(0x10, 0x00, 0xB1, 0x4E))
        feed(pin, receiver, [9000, 4500, 560])
finally:
    receiver.close()

assert out.getvalue().splitlines() == [
    "ADDR=10 CMD=A2",
    "REPEAT",
    "ADDR=10 CMD=B1",
    f"RX_ERROR {receiver.BADDATA}",
    f"RX_ERROR {receiver.BADADDR}",
    f"RX_ERROR {receiver.BADBLOCK}",
], out.getvalue()
assert pin.handler is None and receiver.tim.callback is None
print("PASS: NEC command, repeat, tick wrap, bad checks, short frame, cleanup")
