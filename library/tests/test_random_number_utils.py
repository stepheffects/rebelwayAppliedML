import pytest
from library.random_number_utils import RandomUtils


class TestRandomUtils:
    def test_generate_random_isbn_length(self):
        isbn = RandomUtils.generate_random_isbn()
        assert len(isbn) == 13

    def test_generate_random_isbn_format(self):
        isbn = RandomUtils.generate_random_isbn()
        assert isbn.startswith("978") or isbn.startswith("979")

    def test_generate_random_isbn_is_string(self):
        isbn = RandomUtils.generate_random_isbn()
        assert isinstance(isbn, str)

    def test_generate_random_isbn_uniqueness(self):
        isbn1 = RandomUtils.generate_random_isbn()
        isbn2 = RandomUtils.generate_random_isbn()
        assert isbn1 != isbn2

    def test_generate_random_isbn_all_digits(self):
        isbn = RandomUtils.generate_random_isbn()
        assert isbn.isdigit()

    def test_generate_multiple_isbns(self):
        isbns = [RandomUtils.generate_random_isbn() for _ in range(100)]
        
        for isbn in isbns:
            assert len(isbn) == 13
            assert isbn.startswith("978") or isbn.startswith("979")
            assert isbn.isdigit()
        
        unique_isbns = set(isbns)
        assert len(unique_isbns) > 90