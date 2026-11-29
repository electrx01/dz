from pathlib import Path

from data_reader import DataReader
from rcs_calculator import RCSCalculator
from result_plotter import ResultPlotter
from result_writer import ResultWriter


VARIANT = 14
FILENAME = Path(__file__).with_name("task_rcs_02.txt")


def main():
    diameter, fmin, fmax = DataReader(FILENAME).read(VARIANT)
    frequency, rcs = RCSCalculator().calculate(diameter, fmin, fmax)
    ResultPlotter().draw(frequency, rcs, "rcs_plot.png")
    ResultWriter().save(frequency, rcs, "rcs_result.xml")
    print("Расчёт выполнен. График и XML-файл сохранены.")


if __name__ == "__main__":
    main()
