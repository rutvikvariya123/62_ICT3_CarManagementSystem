# Custom Exception for Salary Restriction
class SalaryException(Exception):
    def __init__(self, message):
        super().__init__(message)


# Car class
class Car:
    def __init__(self, brand, model, price, fuel_type, transmission, color):
        self.brand = brand
        self.model = model
        self.price = price
        self.fuel_type = fuel_type
        self.transmission = transmission
        self.color = color

    def display_details(self):
        return (f"Brand: {self.brand}, Model: {self.model}, Price: ₹{self.price}, "
                f"Fuel: {self.fuel_type}, Transmission: {self.transmission}, Color: {self.color}")


# Showroom Class
class Showroom:
    def __init__(self):
        self.inventory = []

    # Add a car to inventory
    def buy_car(self, car):
        self.inventory.append(car)
        print(f"{car.model} has been added to the showroom.")

    # Remove a car from inventory
    def sell_car(self, model_name):
        for car in self.inventory:
            if car.model == model_name:
                self.inventory.remove(car)
                print(f"{model_name} has been sold.")
                return
        print("Car not found in inventory.")

    # View all available cars
    def view_available_cars(self):
        if not self.inventory:
            print("No cars available in the showroom.")
        else:
            print("\n--- Available Cars ---")
            for car in self.inventory:
                print(f"{car.brand} {car.model} - ₹{car.price}")

    # Display details of a specific car (with salary check)
    def display_car_details(self, model_name, salary):
        try:
            if salary < 100000:
                raise SalaryException("Access Denied! Salary below ₹1,00,000.")
            for car in self.inventory:
                if car.model == model_name:
                    print("\nCar Details:")
                    print(car.display_details())
                    return
            print("Car not found in inventory.")
        except SalaryException as e:
            print(e)


# Menu-driven program
def main():
    showroom = Showroom()

    # Adding some default cars
    showroom.buy_car(Car("Toyota", "Fortuner", s, "Diesel", "Automatic", "White"))
    showroom.buy_car(Car("Maruti", "Swift", 850000, "Petrol", "Manual", "Red"))
    showroom.buy_car(Car("Hyundai", "Creta", 1600000, "Petrol", "Automatic", "Black"))

    while True:
        print("\n--- Car Showroom Management ---")
        print("1. View Available Cars")
        print("2. Display Car Details")
        print("3. Sell a Car")
        print("4. Buy a Car")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            showroom.view_available_cars()

        elif choice == "2":
            model = input("Enter car model name: ")
            salary = int(input("Enter your salary: "))
            showroom.display_car_details(model, salary)

        elif choice == "3":
            model = input("Enter car model name to sell: ")
            showroom.sell_car(model)

        elif choice == "4":
            brand = input("Enter brand: ")
            model = input("Enter model: ")
            price = int(input("Enter price: "))
            fuel = input("Enter fuel type: ")
            trans = input("Enter transmission: ")
            color = input("Enter color: ")
            showroom.buy_car(Car(brand, model, price, fuel, trans, color))

        elif choice == "5":
            print("Thank you for visiting the showroom!")
            break
        else:
            print("Invalid choice! Please try again.")


# Run the program
if __name__ == "__main__":
    main()
