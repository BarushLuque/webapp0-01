
class Animal:
    def __init__(self, name, color):
        self.name = name
        self.color = color
    
    @classmethod
    def get_list(cls):
        
        animals = [
            cls("Aguila", "blanca"),
            cls("Saltamontes", "amarillo"),
            cls("Zorro", "naranja"),
            cls("Tigre", "rayado"),
            cls("Ballena", "azul"),
            cls("Rana", "verde"),
            cls("Oso Polar", "blanco"),
            cls("Pez Payaso", "naranja y blanco")
                    ]
        return animals

