def get_students():
    return [
        {"id": 1, "name": "Amit"},
        {"id": 2, "name": "Neha Shah"}
    ]

def search_student(name):
    students = get_students()

    return [
        student for student in students
        if student["name"].lower() == name.lower()
    ]

if __name__ == "__main__":
    print(get_students())