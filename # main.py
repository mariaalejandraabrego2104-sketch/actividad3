# main.py
from student_registry import Student, StudentRegistry

def main():
    registry = StudentRegistry()

    while True:
        print("\nStudent Registry")
        print("1. Add student")
        print("2. Remove student")
        print("3. Find student")
        print("4. List students")
        print("5. Exit")

        option = input("Seleccione una opción: ")

        if option == "1":
            student_id = input("ID del estudiante: ")
            name = input("Nombre: ")
            age = input("Edad: ")
            student = Student(student_id, name, age)
            registry.add_student(student)

        elif option == "2":
            student_id = input("ID del estudiante a eliminar: ")
            registry.remove_student(student_id)

        elif option == "3":
            student_id = input("ID del estudiante a buscar: ")
            registry.find_student(student_id)

        elif option == "4":
            registry.list_students()

        elif option == "5":
            print("Saliendo...")
            break

        else:
            print("Opción inválida.")

if __name__ == "__main__":
    main()
