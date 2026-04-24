from lcd_api import LcdApi
from machine import I2C
from time import sleep_ms

class I2cLcd(LcdApi):
    def __init__(self, i2c, i2c_addr, num_lines, num_columns):
        self.i2c = i2c
        self.i2c_addr = i2c_addr
        sleep_ms(20)
        self.hal_write_init_nibble(0x30)
        sleep_ms(5)
        self.hal_write_init_nibble(0x30)
        sleep_ms(1)
        self.hal_write_init_nibble(0x30)
        sleep_ms(1)
        self.hal_write_init_nibble(0x20)
        sleep_ms(1)
        super().__init__(num_lines, num_columns)
        self.hal_write_command(0x28)
        self.hal_write_command(0x0C)
        self.hal_write_command(0x06)
        self.clear()

    def hal_write_init_nibble(self, nibble):
        self.i2c.writeto(self.i2c_addr, bytes([nibble | 0x04]))
        self.i2c.writeto(self.i2c_addr, bytes([nibble]))

    def hal_write_command(self, cmd):
        self.hal_write(cmd, 0)

    def hal_write_data(self, data):
        self.hal_write(data, 1)

    def hal_write(self, data, mode):
        high = mode | (data & 0xF0) | 0x08
        low = mode | ((data << 4) & 0xF0) | 0x08
        self.i2c.writeto(self.i2c_addr, bytes([high | 0x04]))
        self.i2c.writeto(self.i2c_addr, bytes([high]))
        self.i2c.writeto(self.i2c_addr, bytes([low | 0x04]))
        self.i2c.writeto(self.i2c_addr, bytes([low]))
