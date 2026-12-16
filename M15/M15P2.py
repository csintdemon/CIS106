class Car:
    def __init__(self, make, model, sticker_price):
        self.make = make
        self.model = model
        self.sticker_price = sticker_price

    def discount_price(self):
        return 0.90 * self.sticker_price

    def display(self):
        print(f"Make: {self.make}")
        print(f"Model: {self.model}")
        print(f"Sticker Price: ${self.sticker_price:,.2f}")
        print(f"Discount Price (90%): ${self.discount_price():,.2f}")


class Sportcar(Car):
    def __init__(self, make, model, sticker_price):
        super().__init__(make, model, sticker_price)
        self.sport_wheels = "N"
        self.sport_engine = "N"
        self.sport_interior = "N"

    def sport_wheels_option(self, value):
        self.sport_wheels = value.upper()

    def sport_engine_option(self, value):
        self.sport_engine = value.upper()

    def sport_interior_option(self, value):
        self.sport_interior = value.upper()

    def updated_price(self):
        price = self.discount_price()
        if self.sport_wheels == "Y":
            price += 1000.00
        if self.sport_engine == "Y":
            price += 3000.00
        if self.sport_interior == "Y":
            price += 2000.00
        return price

    def display(self):
        super().display()
        print(f"Sport Wheels: {self.sport_wheels} (+$1,000.00 if Y)")
        print(f"Sport Engine: {self.sport_engine} (+$3,000.00 if Y)")
        print(f"Sport Interior: {self.sport_interior} (+$2,000.00 if Y)")
        print(f"Updated Price: ${self.updated_price():,.2f}")


# Two Car objects
c1 = Car("Toyota", "Corolla", 25000.00)
c2 = Car("Honda", "Civic", 27000.00)

# Two Sportcar objects with different option combinations
s1 = Sportcar("Ford", "Mustang", 40000.00)
s1.sport_wheels_option("Y")
s1.sport_engine_option("N")
s1.sport_interior_option("Y")

s2 = Sportcar("Chevrolet", "Camaro", 42000.00)
s2.sport_wheels_option("Y")
s2.sport_engine_option("Y")
s2.sport_interior_option("N")


def show_car(label, car):
    print("=" * 45)
    print(label)
    print("=" * 45)
    car.display()
    print()


show_car("CAR 1", c1)
show_car("CAR 2", c2)
show_car("SPORTCAR 1 (Wheels=Y, Engine=N, Interior=Y)", s1)
show_car("SPORTCAR 2 (Wheels=Y, Engine=Y, Interior=N)", s2)
