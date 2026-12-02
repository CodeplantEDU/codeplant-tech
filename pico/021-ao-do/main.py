from machine import ADC, Pin
from time import sleep_ms

ao = ADC(Pin(26))
do = Pin(16, Pin.IN)

while True:
    print("AO:", ao.read_u16(),
          "DO:", do.value())
    sleep_ms(500)
