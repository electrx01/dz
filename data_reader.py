import tomllib
from pathlib import Path


class DataReader:
    def __init__(self, filename):
        self.filename = Path(filename)

    def read(self, record):
        with self.filename.open("rb") as file:
            rows = tomllib.load(file)["data"]

        for row in rows:
            if row["variant"] == record:
                return float(row["D"]), float(row["fmin"]), float(row["fmax"])

        raise ValueError(f"Строка {record} не найдена в файле параметров")
