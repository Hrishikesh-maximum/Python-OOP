class Employee:
    def __init__(self, emp_id, name, emp_dept):
        self.emp_id = emp_id
        self.name = name
        self.emp_dept = emp_dept

    def Display(self):
        print("Employee ID:", self.emp_id)
        print("Name:", self.name)
        print("Department:", self.emp_dept)


class EmployeeManagementSystem:
    def __init__(self):
        self.employees = []

    def add_employee(self, employee):
        self.employees.append(employee)
        return True

    def display(self):
        for employee in self.employees:
            employee.Display()

    def find(self, emp_id):
        for employee in self.employees:
            if employee.emp_id == emp_id:
                employee.Display()
                return
        print("Employee not found!")

    def delete(self, emp_id):
        for employee in self.employees:
            if employee.emp_id == emp_id:
                self.employees.remove(employee)
                print("Employee deleted successfully!")
                return
        print("Employee not found!")


def main():
    system = EmployeeManagementSystem()

    while True:
        print("\nEmployee Management System")
        print(
            "1. Add Employee\n2. Find Employee\n3. Delete Employee\n"
            "4. Display All Employees\n5. Exit"
        )

        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:
                emp_id = int(input("Enter Employee ID: "))
                name = input("Enter Employee Name: ")
                emp_dept = input("Enter Employee Department: ")
                employee = Employee(emp_id, name, emp_dept)
                system.add_employee(employee)
                print("Employee added successfully!")
            elif choice == 2:
                emp_id = int(input("Enter Employee ID to find: "))
                system.find(emp_id)
            elif choice == 3:
                emp_id = int(input("Enter Employee ID to delete: "))
                system.delete(emp_id)
            elif choice == 4:
                system.display()
            elif choice == 5:
                print("Exiting the program.")
                break
            else:
                print("Invalid choice. Please try again.")
        except ValueError:
            print("Invalid input. Please enter a valid number.")


if __name__ == "__main__":
    main()
