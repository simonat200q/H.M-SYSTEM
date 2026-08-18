import os

from hostel import storage


def test_ensure_files_creates_every_record_file(tmp_path):
    store = storage.DataStore(tmp_path)
    created = store.ensure_files()
    assert sorted(created) == sorted(storage.DATA_FILES)
    for name in storage.DATA_FILES:
        assert os.path.exists(store.path(name))


def test_ensure_files_is_idempotent(tmp_path):
    store = storage.DataStore(tmp_path)
    store.ensure_files()
    store.append_line(storage.STUDENT_FILE, "1,jason,\n")
    assert store.ensure_files() == []
    assert store.read_lines(storage.STUDENT_FILE) == ["1,jason,\n"]


def test_ensure_files_creates_missing_directory(tmp_path):
    store = storage.DataStore(tmp_path / "data")
    store.ensure_files()
    assert os.path.isdir(store.path(""))


def test_read_lines_of_missing_file_is_empty(tmp_path):
    assert storage.DataStore(tmp_path).read_lines(storage.STUDENT_FILE) == []


def test_read_lines_skips_blank_lines(tmp_path):
    store = storage.DataStore(tmp_path)
    store.write_lines(storage.STUDENT_FILE, ["1,jason,\n", "\n", "  \n", "2,mary,\n"])
    assert store.read_lines(storage.STUDENT_FILE) == ["1,jason,\n", "2,mary,\n"]


def test_append_line_keeps_existing_records(tmp_path):
    store = storage.DataStore(tmp_path)
    store.append_line(storage.INOUT_FILE, "1,market,\n")
    store.append_line(storage.INOUT_FILE, "2,class,\n")
    assert store.read_lines(storage.INOUT_FILE) == ["1,market,\n", "2,class,\n"]


def test_write_lines_replaces_the_file_contents(tmp_path):
    store = storage.DataStore(tmp_path)
    store.append_line(storage.INOUT_FILE, "1,market,\n")
    store.write_lines(storage.INOUT_FILE, ["3,gym,\n"])
    assert store.read_lines(storage.INOUT_FILE) == ["3,gym,\n"]


def test_path_joins_the_data_directory(tmp_path):
    store = storage.DataStore(tmp_path)
    assert store.path("x.txt") == os.path.join(str(tmp_path), "x.txt")
