import smbus
import time

class MCP3021:
    def __init__(self, dynamic_range, verbose=False):
        self.bus = smbus.SMBus(1)
        self.dynamic_range = dynamic_range
        self.address = 0x4D
        self.verbose = verbose
    def deinit(self):
        self.bus.close()
    def get_number(self):
        data = self.bus.read_word_data(self.address, 0)
        first_byte = data & 0xFF
        second_byte = data >> 8
        number = (first_byte << 6) | (second_byte >> 2)

        if self.verbose:
            print(
                f"Принятые данные: {data}, "
                f"Старший байт: {first_byte:x}, "
                f"Младший байт: {second_byte:x}, "
                f"Число: {number}"
            )
        return number

    def get_voltage(self):
        return self.get_number() * self.dynamic_range / 1024

if __name__ == "__main__":
    DYNAMIC_RANGE = 3.3
    adc = None
    try:
        adc = MCP3021(dynamic_range=DYNAMIC_RANGE)
        while True:
            print(f"Напряжение: {adc.get_voltage():.3f} В")
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nОстановлено пользователем.")
    finally:
        if adc is not None:
            adc.deinit()