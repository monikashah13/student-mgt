from app import get_students

def test_get_students():
    students = get_students()

    assert len(students) == 2
    assert students[0]["name"] == "Amit"