masina_1 = {
    "brand": "Ford",
    "model": "Mustang",
    "an": 1964,
    "pret": 35000,
}

masina_2 = {
    "brand": "BMW",
    "model": "M3",
    "an": 2020,
    "pret": 68000,
}

masina_3 = {
    "brand": "Audi",
    "model": "A4",
    "an": 2018,
    "pret": 22000,
}

masina_4 = {
    "brand": "Mercedes-Benz",
    "model": "C-Class",
    "an": 2021,
    "pret": 45000,
}

masina_5 = {
    "brand": "Porsche",
    "model": "911 Carrera",
    "an": 2022,
    "pret": 115000,
}

masina_6 = {
    "brand": "Volkswagen",
    "model": "Golf",
    "an": 2019,
    "pret": 18500,
}

cars = [masina_1, masina_2, masina_3, masina_4, masina_5, masina_6]

def total_price_cars(cars: list[dict]) -> int:
    total_price = 0
    for car in cars:
        total_price += car["pret"]
    return total_price

def show_cars_format(cars: list[dict]) -> None:
    i = 0
    while i < len(cars):
        car = cars[i]
        print(f"{car["brand"]} \n {car["model"]} \n {car["an"]} \n {car["pret"]}")
        print(i)
        i += 1
    
def append_car_to_list(cars: list) -> None:
    car: dict = {
        "brand": input("Enter the brand of the car \n"),
        "model": input("Enter the model of the car \n"),
        "an": int(input("Enter the year the car is from \n")),
        "pret": int(input("Enter the price of the car \n"))
        }
    cars.append(car)

def delete_car_from_list(cars: list) -> None:
    car_to_delete = int(input("Which car to delete?"))
    cars.pop(car_to_delete)

def show_cars_time_period(cars: list) -> None:
    time_interval_1 = int(input("What is the year to look from?"))
    time_interval_2 = int(input("What is the year to stop at?"))
    for car in cars:
        if time_interval_1 <= car["an"] <= time_interval_2:
            print(f"{car["brand"]} \n {car["model"]} \n {car["an"]} \n {car["pret"]}")

def show_cars_by_brand(cars: list) -> None:
    car_brand = input("Which brand of cars to show?")
    for car in cars:
        if car["brand"] == car_brand:
            print(f"{car["brand"]} \n {car["model"]} \n {car["an"]} \n {car["pret"]}")

def cars_menu() -> None:
    action = 0
    while action != 7:
        action = int(input("1 for total cost of cars. 2 for show cars and index. 3 to add a new car. 4 to delete a car. 5 to show cars between two years. " \
        "6 to show cars by brand. 7 to exit"))
        if action == 1:
            print(total_price_cars(cars))
        elif action == 2:
            show_cars_format(cars)
        elif action == 3:
            append_car_to_list(cars)
        elif action == 4:
            delete_car_from_list(cars)
        elif action == 5:
            show_cars_time_period(cars)
        elif action == 6:
            show_cars_by_brand(cars)
        else:
            raise ValueError("Invalid action")

cars_menu()



