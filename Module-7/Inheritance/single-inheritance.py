# Problem Statement:
# Create a Person class with basic details.
# Inherit it into an Employee class to display employee information.

class Person:
    """Represents a person with basic details."""

    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    def display_person_details(self):
        """Displays basic person details."""
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")


class Employee(Person):
    """Represents an employee, inherited from Person."""

    def __init__(self, name: str, age: int, employee_id: str, location: str):
        super().__init__(name, age)
        self.employee_id = employee_id
        self.location = location

    def display_employee_details(self):
        """Displays employee-specific details."""
        print("Company: XYZ")
        print(f"Employee ID: {self.employee_id}")
        print(f"Work Location: {self.location}")


# Object creation
employee = Employee(
    name="Sushma",
    age=24,
    employee_id="TCS21",
    location="Bangalore"
)

# Display details
employee.display_person_details()
employee.display_employee_details()
