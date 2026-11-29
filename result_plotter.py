import matplotlib.pyplot as plt


class ResultPlotter:
    def draw(self, frequencies, rcs, filename):
        plt.figure(figsize=(9, 5))
        plt.plot(frequencies, rcs, color="navy")
        plt.xlabel("Частота, Гц")
        plt.ylabel("ЭПР, м²")
        plt.title("Зависимость ЭПР сферы от частоты")
        plt.grid(True)
        plt.tight_layout()
        plt.savefig(filename, dpi=180)
        plt.close()
