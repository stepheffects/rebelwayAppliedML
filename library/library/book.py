from dataclasses import dataclass, field
from library.random_number_utils import RandomUtils

@dataclass(frozen=True, order=True, slots=True)
class Book:
    title: str
    author: str
    genre: str
    year: str
    isbn: str = field(default_factory=RandomUtils.generate_random_isbn)

    @property
    def search_string(self):
        return f"{self.title} {self.author} {self.genre} {self.year}"