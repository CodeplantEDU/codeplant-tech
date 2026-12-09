from machine import Pin

print("START")
led = Pin(25, Pin.OUT)
led.value(1)
print("LOG")
