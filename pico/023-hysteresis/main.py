SINGLE = 33_000
ON_AT = 36_000
OFF_AT = 30_000


def step_state(raw, previous):
    if raw >= ON_AT:
        return True
    if raw <= OFF_AT:
        return False
    return previous


def compare(raw, previous):
    return raw >= SINGLE, step_state(raw, previous)


def run():
    from machine import ADC, Pin
    from time import sleep_ms

    adc = ADC(Pin(26))
    led = Pin(25, Pin.OUT, value=0)
    state = False
    print("adc,single,hysteresis")
    while True:
        raw = adc.read_u16()
        single, state = compare(raw, state)
        led.value(int(state))
        print(raw, int(single), int(state), sep=",")
        sleep_ms(100)


if __name__ == "__main__":
    run()
