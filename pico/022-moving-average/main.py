"""Read Pico GP26 and print raw, 4-sample and 8-sample averages."""

ADC_GPIO = 26
SAMPLE_MS = 100
WINDOW_SIZES = (4, 8)


def moving_average(samples, raw, size):
    samples.append(raw)
    if len(samples) > size:
        samples.pop(0)
    return sum(samples) // len(samples)


def main():
    from machine import ADC, Pin
    from time import sleep_ms

    adc = ADC(Pin(ADC_GPIO))
    windows = ([], [])
    print("raw\tavg4\tavg8")
    while True:
        raw = adc.read_u16()
        avg4 = moving_average(windows[0], raw, WINDOW_SIZES[0])
        avg8 = moving_average(windows[1], raw, WINDOW_SIZES[1])
        print(raw, avg4, avg8, sep="\t")
        sleep_ms(SAMPLE_MS)


if __name__ == "__main__":
    main()
