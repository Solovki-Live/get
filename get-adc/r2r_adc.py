import RPi.GPIO as g
import time

class R2R_ADC:
    def __init__(self, dynamic_range, compare_time=0.01, verbose=False):
        self.dynamic_range = dynamic_range
        self.compare_time = compare_time
        self.verbose = verbose
        self.bits_gpio = [26, 20, 19, 16, 13, 12, 25, 11]
        self.comp_gpio = 21

        g.setmode(g.BCM)
        g.setup(self.bits_gpio, g.OUT, initial=0)
        g.setup(self.comp_gpio, g.IN)

    def deinit(self):
        g.output(self.bits_gpio, 0)
        g.cleanup()

    def number_to_dac(self, number):
        number &= 0xFF
        for i, pin in enumerate(self.bits_gpio):
            g.output(pin, (number >> (7 - i)) & 1)

    def _compare(self, number):
        self.number_to_dac(number)
        time.sleep(self.compare_time)
        return g.input(self.comp_gpio)

    def sequential_counting_adc(self):
        for number in range(256):
            if self._compare(number) == 1:
                return number
        return 255

    def get_sc_voltage(self):
        return self.sequential_counting_adc() / 255 * self.dynamic_range

    def successive_approximation_adc(self):
        result = 0
        for bit_index in range(7, -1, -1):
            trial = result | (1 << bit_index)
            comparator_value = self._compare(trial)

            if self.verbose:
                voltage = trial / 255 * self.dynamic_range
                print(f"Бит {bit_index}: пробуем код {trial} "
                      f"({voltage:.3f} В), компаратор: {comparator_value}")

            if comparator_value == 0:
                result = trial
        return result

    def get_sar_voltage(self):
        return self.successive_approximation_adc() / 255 * self.dynamic_range


if __name__ == "__main__":
    adc = R2R_ADC(dynamic_range=3.3)
    try:
        while True:
            print(f"Измеренное напряжение: {adc.get_sar_voltage():.3f} В")
            #time.sleep(1)
    except KeyboardInterrupt:
        print("\nИзмерение остановлено пользователем.")
    finally:
        adc.deinit()