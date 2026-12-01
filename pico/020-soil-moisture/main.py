from machine import ADC, Pin
from time import sleep_ms

sensor = ADC(Pin(26))

while True:
    raw = sensor.read_u16()
    print("raw:", raw)
    sleep_ms(500)
