from machine import I2C, Pin

i2c = I2C(0, sda=Pin(4), scl=Pin(5), freq=100_000)
addresses = i2c.scan()
print("I2C:", [hex(address) for address in addresses])
