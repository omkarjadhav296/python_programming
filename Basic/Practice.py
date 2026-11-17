class Robot:
     
    # constructor
    def __init__(self, name: str, color: str, battery: int = 100):
        self.name = name
        self.color = color
        self.__battery = battery

    def move (self, direction):
        print(f"Robot is moving in {direction}")

    def get_battery(self, b):
        return self.__battery
    
    def set_battery(self, b):
        self.__battery = b

my_Robot = Robot("Lewis", "red", 60)
my_Robot.move("forward")
# print(my_Robot.__battery)  # This will raise an AttributeError since __battery is private

my_Robot.set_battery(80)
print(my_Robot.get_battery(80))
print(my_Robot.__dict__)
 