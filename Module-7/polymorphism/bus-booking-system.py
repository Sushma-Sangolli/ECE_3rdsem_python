"""
Problem Statement:
Demonstrate Polymorphism in a Bus Booking System (Chigari Bus) with detailed parameters.

1. Create a base class 'BusService' with an abstract method 'book_ticket'.
2. Implement multiple derived classes (ACBus, NonACBus, SleeperBus)
   that book tickets differently but use the same method name.
3. Include passenger name, source, destination, number of seats, and travel date.
4. Show how the same interface triggers different behaviors depending on the bus type.
"""

from abc import ABC, abstractmethod
from datetime import datetime

class BusService(ABC):
    """Abstract base class representing a bus service."""

    @abstractmethod
    def book_ticket(self, passenger_name, source, destination, seats, travel_date):
        pass


class ACBus(BusService):
    """AC Bus booking implementation."""
    
    def book_ticket(self, passenger_name, source, destination, seats, travel_date):
        print(f"AC Bus Ticket Booked!")
        print(f"Passenger       : {passenger_name}")
        print(f"Route           : {source} → {destination}")
        print(f"Seats           : {seats}")
        print(f"Travel Date     : {travel_date.strftime('%d-%m-%Y')}")
        print("Enjoy a comfortable air-conditioned ride!\n")


class NonACBus(BusService):
    """Non-AC Bus booking implementation."""
    
    def book_ticket(self, passenger_name, source, destination, seats, travel_date):
        print(f"Non-AC Bus Ticket Booked!")
        print(f"Passenger       : {passenger_name}")
        print(f"Route           : {source} → {destination}")
        print(f"Seats           : {seats}")
        print(f"Travel Date     : {travel_date.strftime('%d-%m-%Y')}")
        print("Affordable and economical ride.\n")


class SleeperBus(BusService):
    """Sleeper Bus booking implementation."""
    
    def book_ticket(self, passenger_name, source, destination, seats, travel_date):
        print(f"Sleeper Bus Ticket Booked!")
        print(f"Passenger       : {passenger_name}")
        print(f"Route           : {source} → {destination}")
        print(f"Seats           : {seats}")
        print(f"Travel Date     : {travel_date.strftime('%d-%m-%Y')}")
        print("Relax and sleep comfortably during your journey.\n")


# Polymorphism in action
if __name__ == "__main__":
    travel_date = datetime(2026, 1, 15)  # Example travel date

    bookings = [
        ACBus(),
        NonACBus(),
        SleeperBus()
    ]

    passenger_info = {
        "passenger_name": "Sushma",
        "source": "Bangalore",
        "destination": "Mysore",
        "seats": 2,
        "travel_date": travel_date
    }

    for bus in bookings:
        bus.book_ticket(**passenger_info)
