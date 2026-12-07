class Vehicle:
    def __init__(self, vehicle_id, model, daily_rate):
        self.vehicle_id = vehicle_id
        self.model = model
        self.daily_rate = daily_rate

    def display_vehicle_info(self):
        print(f"Vehicle ID: {self.vehicle_id}")
        print(f"Model: {self.model}")
        print(f"Daily Rate: {self.daily_rate:} kyats")

    def calculate_rental_cost(self, days):
        return self.daily_rate * days


class Car(Vehicle):
    def __init__(self, vehicle_id, model, daily_rate, car_type):
        super().__init__(vehicle_id, model, daily_rate)
        self.car_type = car_type
        print(f"Car added to fleet: {self.model}")

    def display_vehicle_info(self):
        print("\n--- Car Details ---")
        super().display_vehicle_info()
        print(f"Car Type: {self.car_type}")
        print("----------------------------------")


class Motorbike(Vehicle):
    def __init__(self, vehicle_id, model, daily_rate, bike_type):
        super().__init__(vehicle_id, model, daily_rate)
        self.bike_type = bike_type
        print(f"Motorbike added to fleet: {self.model}")

    def display_vehicle_info(self):
        print("\n--- Motorbike Details ---")
        super().display_vehicle_info()
        print(f"Bike Type: {self.bike_type}")
        print("----------------------------------")


if __name__ == "__main__":
    print("--- Demonstrating Vehicle Rental System ---")

    car = Car("CAR001", "Toyota Alphard", 120000.00, "MPV / Van")
    bike = Motorbike("BIKE001", "Honda Click", 25000.00, "Scooter")

    car.display_vehicle_info()
    print(
        f"Total Rental Cost (3 days): {car.calculate_rental_cost(3):} kyats")
    print("----------------------------------")

    bike.display_vehicle_info()
    print(
        f"Total Rental Cost (5 days): {bike.calculate_rental_cost(5):} kyats")
    print("----------------------------------")
