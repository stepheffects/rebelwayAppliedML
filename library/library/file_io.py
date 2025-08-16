import json
from dataclasses import dataclass, field

@dataclass
class Fstream:
    name: str
    path: str
    extension: str
    data_file: str = field(init=False)

    @classmethod
    def load_json_file(cls, path) -> dict:
        with open(path, "rb") as data_file:
            cls.data_file = json.load(data_file)

        return cls.data_file