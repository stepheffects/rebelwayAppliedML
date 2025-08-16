import pytest
import json
import tempfile
import os
from library.file_io import Fstream


class TestFstream:
    def test_fstream_creation(self):
        fstream = Fstream(
            name="test_file",
            path="/path/to/file",
            extension=".json"
        )
        
        assert fstream.name == "test_file"
        assert fstream.path == "/path/to/file"
        assert fstream.extension == ".json"

    def test_load_json_file_valid_json(self):
        test_data = {"Books": {"123": {"title": "Test Book", "author": "Test Author"}}}
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as temp_file:
            json.dump(test_data, temp_file)
            temp_file_path = temp_file.name
        
        try:
            result = Fstream.load_json_file(temp_file_path)
            assert result == test_data
            assert "Books" in result
            assert "123" in result["Books"]
        finally:
            os.unlink(temp_file_path)

    def test_load_json_file_empty_json(self):
        test_data = {}
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as temp_file:
            json.dump(test_data, temp_file)
            temp_file_path = temp_file.name
        
        try:
            result = Fstream.load_json_file(temp_file_path)
            assert result == test_data
        finally:
            os.unlink(temp_file_path)

    def test_load_json_file_nonexistent_file(self):
        with pytest.raises(FileNotFoundError):
            Fstream.load_json_file("/nonexistent/path/file.json")

    def test_load_json_file_invalid_json(self):
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as temp_file:
            temp_file.write("invalid json content")
            temp_file_path = temp_file.name
        
        try:
            with pytest.raises(json.JSONDecodeError):
                Fstream.load_json_file(temp_file_path)
        finally:
            os.unlink(temp_file_path)

    def test_load_json_file_complex_structure(self):
        test_data = {
            "Books": {
                "978123": {
                    "title": "Complex Book",
                    "author": "Complex Author",
                    "genre": "Fiction",
                    "year": "2023"
                },
                "978456": {
                    "title": "Another Book", 
                    "author": "Another Author",
                    "genre": "Non-fiction",
                    "year": "2022"
                }
            },
            "metadata": {
                "total_books": 2,
                "last_updated": "2023-01-01"
            }
        }
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as temp_file:
            json.dump(test_data, temp_file)
            temp_file_path = temp_file.name
        
        try:
            result = Fstream.load_json_file(temp_file_path)
            assert result == test_data
            assert len(result["Books"]) == 2
            assert result["metadata"]["total_books"] == 2
        finally:
            os.unlink(temp_file_path)