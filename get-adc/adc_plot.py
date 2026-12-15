import matplotlib.pyplot as plt

def plot_voltage_vs_time(time, voltage, max_voltage):
    
    plt.figure(figsize=(10, 6))
    plt.plot(time, voltage)

    plt.title("Зависимость напряжения от времени")
    plt.xlabel("Время, с")
    plt.ylabel("Напряжение, В")

    plt.xlim(time[0], time[-1] if len(time) > 1 else time[0] + 1)
    plt.ylim(0, max_voltage)

    plt.grid(True)
    
    plt.savefig("RC1_voltage_plot.png", dpi=300)
    print("График напряжения сохранен в файл voltage_plot.png")
    
    plt.show()


def plot_sampling_period_hist(time):
    sampling_periods = []
    for i in range(1, len(time)):
        sampling_periods.append(time[i] - time[i - 1])

    plt.figure(figsize=(10, 6))
    plt.hist(sampling_periods)

    plt.title("Распределение периодов измерений")
    plt.xlabel("Период измерения, с")
    plt.ylabel("Количество измерений")

    #plt.xlim(0, 0.06)
    plt.grid(True)
    
    plt.savefig("RC1_histogram_plot.png", dpi=300)
    print("Гистограмма сохранена в файл histogram_plot.png")
    
    plt.savefig('rc-plot.png', dpi = 300)

if __name__ == "__main__":
    time_values = []
    voltage_values = []
    with open("data.csv", "r", encoding = "utf-8") as file:
        next(file)
        for line in file:
            t, u = line.split(",")
            time_values.append(float(t))
            voltage_values.append(float(u))
    plot_voltage_vs_time(time_values, voltage_values, 5.0)
