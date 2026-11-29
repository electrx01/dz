from pathlib import Path


class DataReader:
    def __init__(self, filename):
        self.filename = Path(filename)

    def read(self, variant):
        for line in self.filename.read_text(encoding="utf-8").splitlines():
            parts = line.split()
            if len(parts) == 4 and parts[0] == str(variant):
                return tuple(map(float, parts[1:]))
        raise ValueError(f"Вариант {variant} не найден в файле")
