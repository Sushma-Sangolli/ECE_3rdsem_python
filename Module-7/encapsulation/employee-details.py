"""
Problem Statement:
Design an Employee Salary Management System using Encapsulation.

1. Create an 'Employee' class with a private salary variable.
2. Provide getter and setter methods for controlled access.
3. Allow salary revision only when the new salary is higher
   than the existing salary.
4. Prevent direct modification of salary data.
"""

class Employee:
    """Represents an employee with protected salary information."""

    def __init__(self, name, salary):
        self.name = name
        self.__salary = salary   # Private variable

    def get_salary(self):
        """Returns the employee's current salary."""
        print(f"Current Salary: ₹{self.__salary}")

    def set_salary(self, amount):
        """
        Updates salary only if the new amount is greater
        than the current salary.
        """
        if amount > self.__salary:
            self.__salary = amount
            return f"Salary updated successfully to ₹{self.__salary}"
        else:
            return "Salary update failed: New salary must be higher than current salary."


# Main execution
if __name__ == "__main__":
    employee = Employee("Sushma", 50000)

    print(f"Employee Name: {employee.name}")
    employee.get_salary()

    print(employee.set_salary(90000))

    # Attempt to access private variable directly
    try:
        print(employee.__salary)
    except AttributeError as error:
        print(f"Direct access error: {error}")
