class Cars:
    def __init__(self, name, model, age):
        self.name = name
        self.model = model
        self.age = age

    @classmethod
    def get_cars(cls):

        cars= [
            cls("Honda", "Civic Type R", "2023"),
            cls("Ford", "Mustang GT", "1969"),
            cls("Porsche", "911 Carrera S", "2024"),
            cls("Toyota", "Supra", "1994"),
            cls("Chevrolet", "Corvette Stingray", "2020"),
            cls("Nissan", "Skyline GT-R", "1999")
        ]
        
        return cars
    