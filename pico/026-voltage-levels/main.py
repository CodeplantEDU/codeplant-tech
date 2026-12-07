from machine import ADC, Pin
from time import sleep_ms

ADC_REF_V = 3.3  # Nominal reference. The actual ADC_VREF may differ.
R_TOP = 10_000
R_BOTTOM = 15_000


def read_voltages(adc):
    raw = sum(adc.read_u16() for _ in range(16)) / 16
    node_v = raw * ADC_REF_V / 65_535
    vbus_v = node_v * (R_TOP + R_BOTTOM) / R_BOTTOM
    return node_v, vbus_v


def main():
    adc = ADC(Pin(26))
    while True:
        node_v, vbus_v = read_voltages(adc)
        print("ADC {:.2f} V | VBUS est. {:.2f} V".format(node_v, vbus_v))
        sleep_ms(1000)


if __name__ == "__main__":
    main()
