"""
Module 3 Lab
Hunter Crandall
The purpose of this lab is to practice using classes and objects in Python.
"""
# Superclass
class Vehicle:
    def __init__(self, vehicle_type):
        self.vehicle_type = vehicle_type
# Subclass
class Automobile(Vehicle):
    def __init__(self, vehicle_type, year, make, model, doors, roof):
        super().__init__(vehicle_type)
        self.year = year
        self.make = make
        self.model = model
        self.doors = doors
        self.roof = roof
# Method to display vehicle information
    def display_info(self):
        print("\nVehicle Information:")
        print(f"  Vehicle Type: {self.vehicle_type}")
        print(f"  Year: {self.year}")
        print(f"  Make: {self.make}")
        print(f"  Model: {self.model}")
        print(f"  Number of Doors: {self.doors}")
        print(f"  Roof Type: {self.roof}")

#Main function to run the program
def main():
    car = None

    while True:
        answer = input("\nDo you want to see car information or enter new car information? (see/enter/exit): ").strip().lower()
        if answer == 'enter':
            vehicle_type = "car"  # Hardcoded as per your original spec
            try:
                year = int(input("Enter year: "))
                make = input("Enter make: ")
                model = input("Enter model: ")
                doors = int(input("Enter number of doors (2 or 4): "))
                roof = input("Enter roof type (solid or sun roof): ")
                car = Automobile(vehicle_type, year, make, model, doors, roof)
                print("\nCar information saved.")
            except ValueError:
                print("Invalid input. Please enter numeric values for year and doors.")
        elif answer == 'see':
            if car:
                car.display_info()
            else:
                print("No car information available. Please enter details first.")
        elif answer == 'exit':
            print("Exiting the program.")
            break
        else:
            print("Invalid option. Please type 'see', 'enter', or 'exit'.")
# Run the main function
if __name__ == "__main__":
    main()