from machine import Pin, I2C
from i2c_lcd import I2cLcd
import time

i2c = I2C(0, scl=Pin(1), sda=Pin(0), freq=100000)

lcd = I2cLcd(i2c, 0x27, 2, 16)  # change if needed

lcd.clear()
lcd.putstr("Hello Noushaba")

lcd.move_to(0,1)
lcd.putstr("LCD Working!")

while True:
    pass
