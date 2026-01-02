from app.utils import write_file, read_file


def test_read_write(tmp_path):
    p = tmp_path / "x.txt"
    write_file(p, "hello")
    assert read_file(p) == "hello"
