import pytest
from csv_organizer import (read_records, write_records, search_records,
    filter_records, calculate_stats, add_record, remove_record)

DATA = [
    {"id": 1, "name": "Ali", "age": 22, "grade": 90.0},
    {"id": 2, "name": "Sara", "age": 23, "grade": 95.0},
    {"id": 3, "name": "Ahmed", "age": 21, "grade": 75.0},
]

def test_csv_round_trip(tmp_path):
    file = tmp_path / "students.csv"
    write_records(file, DATA)
    assert read_records(file) == DATA

def test_missing_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        read_records(tmp_path / "missing.csv")

def test_search_case_insensitive():
    assert search_records(DATA, "aLI") == [DATA[0]]

def test_filter_minimum_grade():
    assert filter_records(DATA, 90) == DATA[:2]

def test_filter_rejects_out_of_range():
    with pytest.raises(ValueError):
        filter_records(DATA, 101)

def test_statistics():
    result = calculate_stats(DATA)
    assert result["count"] == 3
    assert result["average"] == pytest.approx(86.6666667)
    assert result["highest"] == 95
    assert result["lowest"] == 75

def test_empty_statistics_rejected():
    with pytest.raises(ValueError):
        calculate_stats([])

def test_add_assigns_next_id():
    assert add_record(DATA, "Omar", 22, 88)[-1] == {
        "id": 4, "name": "Omar", "age": 22, "grade": 88.0}

def test_duplicate_name_rejected():
    with pytest.raises(ValueError):
        add_record(DATA, "ali", 20, 80)

def test_remove_record():
    assert remove_record(DATA, 2) == [DATA[0], DATA[2]]

def test_unknown_id_rejected():
    with pytest.raises(ValueError):
        remove_record(DATA, 999)
