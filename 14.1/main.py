class Restaurant:
    def __init__(self, restaurant_name, cuisine_type, rating = 0):
        self.name = restaurant_name
        self.type = cuisine_type
        self.rating = rating

    def describe_restaurant(self):
        print(f"Ресторан: {self.name}")
        print(f"Тип кухни: {self.type}")
        print(f"Рейтинг: {self.rating}")

    def open_restaurant(self):
        print(f"Ресторан {self.name} открыт")

    def update_rating(self, new_raiting):
        self.rating = new_raiting
        print(f"Рейтинг ресторана {self.name} обновлен до {self.rating}")

class IceCreamStand(Restaurant):
    def __init__(self, restaurant_name, cuisine_type = "Мороженое", rating = 0):
        super().__init__(restaurant_name, cuisine_type, rating)
        self.flavors = []

    def flavors1(self):
        print(f"В кафе-мороженом {self.name} доступно следующее: ")
        for flavors in self.flavors:
            print(f" - {flavors}")

stand = IceCreamStand("Морожка")
stand.flavors = ["Шоколадное", "Ванильное", "С орехами"]
stand.describe_restaurant()
print("---")
stand.flavors1()