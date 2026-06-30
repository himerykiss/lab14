import tkinter as tk
from tkinter import messagebox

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

stand = IceCreamStand("Морожка", "Адрес", "Время работы")

root = tk.Tk()
root.title("Редактор")
root.geometry("1000x600")
root.resizable(False, False)
root.configure(bg = "#ffffff")

def upd():
    menu_text.delete("1.0", tk.END)
    menu_text.insert(tk.END, f"Кафе: {stand.name} \n")
    menu_text.insert(tk.END, f"Адрес: {stand.location} \n")
    menu_text.insert(tk.END, f"Время работы: {stand.hours} \n")
    menu_text.insert(tk.END, "\n")

    menu_text.insert(tk.END, "Классика: \n")
    for classic in stand.flavors:
        menu_text.insert(tk.END, f"{classic} \n")
    menu_text.insert(tk.END, "\n")

    menu_text.insert(tk.END, "На палочке: \n")
    for stick in stand.stick:
        menu_text.insert(tk.END, f"{stick} \n")
    menu_text.insert(tk.END, "\n")

    menu_text.insert(tk.END, "Мягкое: \n")
    for soft in stand.soft:
        menu_text.insert(tk.END, f"{soft} \n")
    menu_text.insert(tk.END, "\n")

def classic():
    flavor = insert_classic.get()
    if flavor:
        if flavor not in stand.flavors:
            stand.flavors.append(flavor)
            insert_classic.delete(0, tk.END)
            upd()
        else:
            messagebox.showwarning("Такой сорт уже есть!")
    else:
        messagebox.showwarning("Ошибка")

def stick():
    item = insert_stick.get()
    if item:
        if item not in stand.stick:
            stand.stick.append(item)
            insert_stick.delete(0, tk.END)
            upd()
        else:
            messagebox.showwarning("Такой сорт уже есть!")
    else:
        messagebox.showwarning("Ошибка")

def soft():
    item = insert_soft.get()
    if item:
        if item not in stand.soft:
            stand.soft.append(item)
            insert_soft.delete(0, tk.END)
            upd()
        else:
            messagebox.showwarning("Такой сорт уже есть!")
    else:
        messagebox.showwarning("Ошибка")


title = tk.Label(root, text = f"Панель {stand.name}", font = ("Arial", 14, "bold"), bg = "#ffffff", fg = "#bbbbbb")
title.pack(pady = 10)

frame = tk.Frame(root, bg = "#ffffff")
frame.pack(padx = 20, pady = 10, fill = tk.BOTH, expand = True)

left_frame = tk.LabelFrame(frame, text = "Редактирование позиций", font = ("Arial", 10, "bold"), padx = 10, pady = 10, bg = "#f4f4f9")
left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))

tk.Label(left_frame, text="Классический сорт:", bg="#ffffff").pack(anchor="w")
insert_classic = tk.Entry(left_frame, width=25, font=("Arial", 10))
insert_classic.pack(pady=2)
tk.Button(left_frame, text = "Добавить классику", command = classic, bg = "#e1f5fe", fg = "#0288d1").pack(pady=(0, 15), fill=tk.X)

tk.Label(left_frame, text="Сорт на палочке:", bg="#ffffff").pack(anchor="w")
insert_stick = tk.Entry(left_frame, width=25, font=("Arial", 10))
insert_stick.pack(pady=2)
tk.Button(left_frame, text = "Добавить на палочке", command = stick, bg = "#e1f5fe", fg = "#0288d1").pack(pady=(0, 15), fill=tk.X)

tk.Label(left_frame, text="Мягкий сорт:", bg="#ffffff").pack(anchor="w")
insert_soft = tk.Entry(left_frame, width=25, font=("Arial", 10))
insert_soft.pack(pady=2)
tk.Button(left_frame, text = "Добавить мягкое", command = soft, bg = "#e1f5fe", fg = "#0288d1").pack(pady=(0, 15), fill=tk.X)

right_frame = tk.LabelFrame(frame, text = "Меню", font = ("Arial", 10, "bold"), padx = 10, pady = 10, bg="#f4f4f9")
right_frame.pack(side = tk.RIGHT, fill = tk.BOTH, expand = True)

menu_text = tk.Text(right_frame, width = 35, height = 20, font = ("Calibri", 14), bg = "#fafafa", fg = "#333")
menu_text.pack(fill = tk.BOTH, expand = True)

upd()
root.mainloop()
