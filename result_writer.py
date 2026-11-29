import json
from pathlib import Path


class ResultWriter:
    def save(self, frequencies, rcs, filename):
        rows = []
        for f, value in zip(frequencies, rcs):
            rows.append({
                "freq": float(f),
                "lambda": 299792458 / float(f),
                "rcs": float(value),
            })

        Path(filename).write_text(
            json.dumps({"data": rows}, indent=2, ensure_ascii=False),
            encoding="utf-8",
        )
