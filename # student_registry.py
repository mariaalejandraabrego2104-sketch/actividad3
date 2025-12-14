# student_registry.py

class Student:
    def __init__(self, student_id, name, age):
        self.student_id = student_id
        self.name = name
        self.age = age

    def __str__(self):
        return f"ID: {self.student_id} - Name: {self.name} - Age: {self.age}"


class StudentRegistry:
    def __init__(self):
        self.students = []

    def add_student(self, student):
        for s in self.students:
            if s.student_id == student.student_id:
                print("El estudiante ya está registrado.")
                return
        self.students.append(student)
        print("Estudiante agregado.")

    def remove_student(self, student_id):
        for s in self.students:
            if s.student_id == student_id:
                self.students.remove(s)
                print("Estudiante eliminado.")
                return
        print("No se encontró el estudiante.")

    def find_student(self, student_id):
        for s in self.students:
            if s.student_id == student_id:
                print(s)
                return
        print("No se encontró el estudiante.")

    def list_students(self):
        if len(self.students) == 0:
            print("No hay estudiantes registrados.")
        else:
            print("Lista de estudiantes:")
            for s in self.students:
                print(s)

                
