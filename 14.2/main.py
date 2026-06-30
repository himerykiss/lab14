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
    def __init__(self, restaurant_name, location, hours, cuisine_type = "Мороженое", rating = 0):
        super().__init__(restaurant_name, cuisine_type, rating)
        self.flavors = []
        self.location = location
        self.hours = hours
        self.stick = []
        self.soft = []

    def describe_restaurant(self):
        super().describe_restaurant()
        print(f"Адрес: {self.location}")
        print(f"Время работы: {self.hours}")

    def add(self, flavor):
        if flavor not in self.flavors:
            self.flavors.append(flavor)
            print(f"Добавлен новый сорт! ({flavor})")

    def remove(self, flavor):
        if flavor in self.flavors:
            self.flavors.remove(flavor)
            print(f"Сорт был удален! {flavor}")
        else:
            print(f"Сорт {flavor} не найден")

    def avaiable(self, flavor):
        if flavor in self.flavors:
            print(f"Сорт {flavor} есть в наличии")
            return True
        else:
            print(f"Сорта {flavor} нет в наличии")
            return False

    def add_stick(self, item):
        self.stick.append(item)
        print(f"Добавлен сорт {item}(на палочке)")

    def add_soft(self, item):
        self.soft.append(item)
        print(f"Добавлен сорт {item}(мягкое)")

    def show(self):
        print(self.name)

        if self.flavors:
            print(f"Классика: {self.flavors}")
        else:
            print("Пусто")

        if self.stick:
            print(f"На палочке: {self.stick}")
        else:
            print("Пусто")

        if self.soft:
            print(f"Мягкое: {self.soft}")
        else:
            print("Пусто")

stand = IceCreamStand("Морожка", "Адрес", "Время работы")

stand.describe_restaurant()
print("---")

stand.add("Ванильное")
stand.add("Шоколадное")
stand.add("С орехами")
print("---")
stand.remove("Шоколадное")
print("---")
stand.avaiable("Ванильное")
print("---")

stand.add_stick("Эскимо")
stand.add_soft("Рожок")
print("---")

stand.show()
