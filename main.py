from pathlib import Path

from data_reader import DataReader
from rcs_calculator import RCSCalculator
from result_plotter import ResultPlotter
from result_writer import ResultWriter


VARIANT = 21
DATA_RECORD = 1  # В выданном файле есть только записи 1–20; номер нужно уточнить.
FOLDER = Path(__file__).parent


def main():
    diameter, fmin, fmax = DataReader(FOLDER / "task_rcs_01.toml").read(DATA_RECORD)
    frequencies, rcs = RCSCalculator().calculate(diameter, fmin, fmax)
    ResultPlotter().draw(frequencies, rcs, FOLDER / "rcs_plot.png")
    ResultWriter().save(frequencies, rcs, FOLDER / "rcs_result.json")
    print(f"Вариант {VARIANT}: пример расчёта по записи № {DATA_RECORD}.")
    print("Файлы rcs_plot.png и rcs_result.json сохранены.")


if __name__ == "__main__":
    main()
