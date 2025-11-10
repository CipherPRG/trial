class car:
    def __init__(self,make,model):
        self.make = make
        self.model = model
        print(f'The car name is {make} and the model is {model}')
Camry = car('camry',1990)
Mustang = car('mustang',1970)
print(f'The first car is {Camry.make} and the year is {Camry.model}')
print(f'The second car is {Mustang.make} and the year is {Mustang.model}')


        