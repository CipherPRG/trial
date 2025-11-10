class Car:
    def __init__(self, make, model):
        self.make = make
        self.model = model

    # This is a METHOD. It's a function that belongs to the Car class.
    def display_info(self):
        # Notice we use 'self' to access the object's own data.
        print(f"This car is a {self.make} {self.model}.")
    def start_engine(self):
        print(f"The {self.make} {self.model} is now running ")
class ElectricCar(Car):
    def charging(self):
        print(f'The {self.make} {self.model} is now charging ')


# Create an object
my_car = Car("Toyota", "Camry")
my_evcar = ElectricCar("Tesla","Model Y")

# Call the method on the object
my_car.display_info()
my_car.start_engine()
my_evcar.start_engine()
my_evcar.charging()