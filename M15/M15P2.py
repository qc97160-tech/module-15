class Car:
    def __init__(self, make, model, sticker_price):
        self.make = make
        self.model = model
        self.sticker_price = sticker_price

    def get_make(self):
        return self.make

    def get_model(self):
        return self.model

    def get_sticker_price(self):
        return self.sticker_price

    def discount_price(self):
        return self.sticker_price * 0.90

    def updated_price(self):
        return self.discount_price()

    def display(self):
        print(f"{self.get_make()} {self.get_model()}")
        print(f"Sticker price: ${self.get_sticker_price():,.2f}")
        print(f"Updated price: ${self.updated_price():,.2f}")
        print()

class Sportcar(Car):
    def __init__(self, make, model, sticker_price, wheels, engine, interior):
        super().__init__(make, model, sticker_price)
        self.wheels = wheels
        self.engine = engine
        self.interior = interior

    def sport_wheels(self):
        if self.wheels == "Y":
            return 1000
        return 0

    def sport_engine(self):
        if self.engine == "Y":
            return 3000
        return 0

    def sport_interior(self):
        if self.interior == "Y":
            return 2000
        return 0

    def updated_price(self):
        return self.discount_price() + self.sport_wheels() + self.sport_engine() + self.sport_interior()

    def display(self):
        print(f"{self.get_make()} {self.get_model()}")
        print(f"Wheels: {self.wheels}  Engine: {self.engine}  Interior: {self.interior}")
        print(f"Sticker price: ${self.get_sticker_price():,.2f}")
        print(f"Updated price: ${self.updated_price():,.2f}")
        print()

print("Cars")
print("-" * 30)
car1 = Car("Honda", "Civic", 25000)
car2 = Car("Toyota", "Camry", 30000)
car1.display()
car2.display()

print("Sportcars")
print("-" * 30)
sportcar1 = Sportcar("Ford", "Mustang", 40000, "Y", "N", "Y")
sportcar2 = Sportcar("Chevrolet", "Corvette", 60000, "N", "Y", "N")
sportcar1.display()
sportcar2.display()

print("All combinations of options")
print("-" * 30)
for wheels in ["N", "Y"]:
    for engine in ["N", "Y"]:
        for interior in ["N", "Y"]:
            sportcar = Sportcar("Ford", "Mustang", 40000, wheels, engine, interior)
            sportcar.display()
