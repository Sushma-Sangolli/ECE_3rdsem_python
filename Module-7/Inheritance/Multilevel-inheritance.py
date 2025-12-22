"""
Problem Statement:
Demonstrate Multilevel Inheritance using a family hierarchy.

1. Create a base class 'GrandFather' with basic details.
2. Derive a class 'Father' from 'GrandFather'.
3. Derive a class 'Son' from 'Father'.
4. Display details from all levels of inheritance.
"""

class GrandFather:
    """Base class representing the grandfather."""

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_grandfather_details(self):
        print(f"Grandfather Name : {self.name}")
        print(f"Grandfather Age  : {self.age}")


class Father(GrandFather):
    """Derived class representing the father."""

    def __init__(self, grandfather_name, grandfather_age, father_name, father_age):
        super().__init__(grandfather_name, grandfather_age)
        self.father_name = father_name
        self.father_age = father_age

    def display_father_details(self):
        print(f"Father Name      : {self.father_name}")
        print(f"Father Age       : {self.father_age}")


class Son(Father):
    """Derived class representing the son."""

    def __init__(self, grandfather_name, grandfather_age,
                 father_name, father_age,
                 son_name, son_age):
        super().__init__(grandfather_name, grandfather_age, father_name, father_age)
        self.son_name = son_name
        self.son_age = son_age

    def display_son_details(self):
        print(f"Son Name         : {self.son_name}")
        print(f"Son Age          : {self.son_age}")


# Main execution
if __name__ == "__main__":
    family = Son(
        grandfather_name="XYZ",
        grandfather_age=80,
        father_name="ABC",
        father_age=55,
        son_name="PQR",
        son_age=20
    )

    family.display_grandfather_details()
    family.display_father_details()
    family.display_son_details()
