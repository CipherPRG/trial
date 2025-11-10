# Challenge: The Car Counter

# --- Problem Statement ---
# Modify the `Car` class to keep track of how many `Car` objects have been created.
# This is a common pattern for tracking metadata about a class as a whole.

# --- Core OOP Concept ---
# This challenge focuses on CLASS VARIABLES. Your goal is to use a variable that
# is shared across all instances of a class to maintain a global count.

# --- Requirements ---
# 1. Add a class variable named `car_count` to the `Car` class and initialize it to 0.
# 2. In the `__init__` method, increment this shared `car_count` every time a
#    new `Car` object is created.
# 3. Create at least three `Car` objects.
# 4. After creating the objects, print the value of the class variable to verify
#    that it has correctly counted all the instances.

# --- Example Usage ---
# car1 = Car("Toyota", "Camry")
# car2 = Car("Ford", "Mustang")
# car3 = Car("Honda", "Civic")
# print(f"Total cars created: {Car.car_count}") # Expected: Total cars created: 3

# --- Your Code Goes Below ---
class car:
    car_count = 0
    def __init__(self,model,year):
        self.model = model
        self.year = year
        car.car_count += 1
car1 = car("Camry",1990)
car2 = car("Mustang",1970)
car3 = car("Civic",2010)
print(f"The number of cars is {car.car_count}")
        