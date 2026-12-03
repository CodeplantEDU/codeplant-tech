"""Repeatable software check. Run on a PC with Python 3."""

from main import moving_average

SAMPLES = (
    10000, 10200, 9800, 10100, 9900, 10200, 9800, 10000,
    20000, 20200, 19800, 20100, 19900, 20200, 19800, 20000,
)


JITTER = (10000, 10200, 9800, 10100, 9900, 10080, 10200, 9880, 9960, 10180, 10000, 9820, 10050, 10200, 9910, 9890, 9900, 10070, 10030, 10160, 9800, 10010, 10060, 10120)

def averages(values, size):
    window = []
    return [moving_average(window, value, size) for value in values]


if __name__ == "__main__":
    assert averages([0, 65535, 0, 65535, 0], 4) == [0, 32767, 21845, 32767, 32767]
    for size in (4, 8):
        expected = [
            sum(SAMPLES[max(0, i + 1 - size):i + 1]) // min(i + 1, size)
            for i in range(len(SAMPLES))
        ]
        assert averages(SAMPLES, size) == expected
    raw_span = max(JITTER) - min(JITTER)
    avg4 = averages(JITTER, 4)[7:]
    avg8 = averages(JITTER, 8)[7:]
    assert max(avg8) - min(avg8) < max(avg4) - min(avg4) < raw_span
    step = [10000] * 8 + [20000] * 8
    avg4 = averages(step, 4)
    avg8 = averages(step, 8)
    assert avg4[8] == 12500 and avg4[11] == 20000
    assert avg8[8] == 11250 and avg8[14] < 20000 and avg8[15] == 20000
    print("PASS: startup, ADC endpoints, rolling windows and step response")
