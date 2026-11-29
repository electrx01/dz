from pathlib import Path
from xml.etree import ElementTree as ET


class ResultWriter:
    def save(self, frequencies, rcs, filename):
        root = ET.Element("data")
        wavelengths = 299792458 / frequencies
        columns = [
            ("frequencydata", "f", frequencies),
            ("lambdadata", "lambda", wavelengths),
            ("rcsdata", "rcs", rcs),
        ]
        for section_name, item_name, values in columns:
            section = ET.SubElement(root, section_name)
            for value in values:
                ET.SubElement(section, item_name).text = f"{value:.9e}"

        ET.indent(root, space="    ")
        xml = ET.tostring(root, encoding="unicode")
        Path(filename).write_text(
            '<?xml version="1.1" encoding="UTF-8" ?>\n' + xml,
            encoding="utf-8",
        )
