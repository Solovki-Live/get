import time

import adc_plot
from r2r_adc import R2R_ADC


duration = 3.0
dynamic_range = 3.3
times = []
voltages = []
adc = None

try:
    adc = R2R_ADC(dynamic_range=dynamic_range, compare_time=0.0001)
    start = time.perf_counter()

    while time.perf_counter() - start < duration:
        voltages.append(adc.get_sc_voltage())
        times.append(time.perf_counter() - start)

    adc_plot.plot_voltage_vs_time(times, voltages, dynamic_range)
    adc_plot.plot_sampling_period_hist(times)
except KeyboardInterrupt:
    print("\nЭксперимент прерван пользователем.")
finally:
    if adc is not None:
        adc.deinit()