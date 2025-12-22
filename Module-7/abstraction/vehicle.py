"""
Problem Statement:
Design a vehicle startup system using Abstraction and Encapsulation.

1. Create an abstract base class 'Vehicle' that defines a standard
   interface for starting any vehicle.
2. Implement a concrete class 'Car' that provides the actual
   startup mechanism.
3. Hide the internal startup steps (fuel check, ignition, sensors)
   using private methods to ensure encapsulation.
4. Demonstrate how abstraction exposes only essential behavior
   while encapsulation protects internal implementation details.
"""

from abc import ABC, abstractmethod


class Vehicle(ABC):
    """Abstract base class defining vehicle behavior."""

    @abstractmethod
    def start(self):
        """Start the vehicle."""
        pass


class Car(Vehicle):
    """Concrete class representing a car."""

    def start(self):
        print("Starting the car...")
        self.__check_fuel()
        self.__start_ignition()
        self.__check_sensors()
        print("Car started successfully!")

    # Private methods (Encapsulation)
    def __check_fuel(self):
        print("Fuel check completed successfully")

    def __start_ignition(self):
        print("Engine ignition started")

    def __check_sensors(self):
        print("All sensors are functioning properly")


# Main execution
if __name__ == "__main__":
    car = Car()
    car.start()
