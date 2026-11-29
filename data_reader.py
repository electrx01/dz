import tomllib
from pathlib import Path


class DataReader:
    def __init__(self, filename):
        self.filename = Path(filename)

    def read(self):
        with self.filename.open("rb") as file:
            data = tomllib.load(file)["data"][0]

        return float(data["D"]), float(data["fmin"]), float(data["fmax"])
