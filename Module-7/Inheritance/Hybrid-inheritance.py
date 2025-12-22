"""
Problem Statement:
Design an Employee Management System using Hybrid Inheritance.

1. Create a base class 'Employee' that defines common employee behavior.
2. Create two derived classes:
   - 'Developer' to represent development-related responsibilities.
   - 'Tester' to represent testing-related responsibilities.
3. Create a 'HR' class that inherits from both 'Developer' and 'Tester',
   demonstrating Hybrid Inheritance.
4. Show how the HR role can access responsibilities of developers, testers,
   and common employee features.
"""

class Employee:
    """Base class representing a generic employee."""

    def emp_details(self):
        print("Employee: Common employee policies and responsibilities")


class Developer(Employee):
    """Derived class representing a developer role."""

    def dev_role(self):
        print("Developer: Works on application development and coding")


class Tester(Employee):
    """Derived class representing a tester role."""

    def tester_role(self):
        print("Tester: Tests the application and reports bugs")


class HR(Tester, Developer):
    """Derived class demonstrating hybrid inheritance."""

    def hr_role(self):
        print("HR: Manages developers and testers and handles HR operations")


# Main execution
if __name__ == "__main__":
    hr_employee = HR()

    hr_employee.hr_role()
    hr_employee.dev_role()
    hr_employee.tester_role()
    hr_employee.emp_details()
