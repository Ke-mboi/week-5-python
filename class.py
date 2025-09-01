# Base class
class Smartphone:
    def __init__(self, brand, model, battery_life):
        self.brand = brand          # Public attribute
        self.model = model
        self.__battery_life = battery_life  # Encapsulated attribute 🔒

    def make_call(self, number):
        print(f"Calling {number} from {self.brand} {self.model} 📞")

    def check_battery(self):
        print(f"Battery life: {self.__battery_life}%")

# Inherited class (specialized smartphone)
class GamingPhone(Smartphone):
    def __init__(self, brand, model, battery_life, cooling_system):
        super().__init__(brand, model, battery_life)
        self.cooling_system = cooling_system

    def play_game(self, game_name):
        print(f"Playing {game_name} on {self.brand} {self.model} 🎮")

# Create objects
phone1 = Smartphone("Apple", "iPhone 15", 80)
phone2 = GamingPhone("Asus", "ROG Phone 7", 100, "Advanced Cooling")

phone1.make_call("0703446901")
phone1.check_battery()

phone2.make_call("0712345678")
phone2.check_battery()
phone2.play_game("Genshin Impact")
