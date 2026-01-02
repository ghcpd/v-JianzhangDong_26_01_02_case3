import os
from app import utils


def test_read_write_file(tmp_path):
    p = tmp_path / 'subdir' / 'f.txt'
    utils.write_file(str(p), 'hello')
    assert utils.read_file(str(p)) == 'hello'
