import unittest
import os
import tempfile
from app.utils import read_file, write_file

class TestUtils(unittest.TestCase):
    def test_write_read_file(self):
        with tempfile.NamedTemporaryFile(mode='w', delete=False) as f:
            temp_path = f.name
        try:
            content = "Test content"
            write_file(temp_path, content)
            read_content = read_file(temp_path)
            self.assertEqual(read_content, content)
        finally:
            os.unlink(temp_path)

    def test_read_nonexistent_file(self):
        with self.assertRaises(FileNotFoundError):
            read_file("nonexistent.txt")

if __name__ == "__main__":
    unittest.main()