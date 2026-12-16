class Car:
    def __init__(self, brand, model):
        self.__brand = brand # __ lagane se variable private ho jate hai yaha par
        self.model = model # ese private variable access karne ke liye hame getter banana padega
    def get_brand(self):
        return self.__brand
    def printname(self):
        print(f"company of car is {self.__brand} and model is {self.model}")
class ElectricCar(Car):
    def __init__(self, brand, model, batterysize):
        super().__init__(brand, model) # super method se jis class se hamne inherit kiya hai uski cheeze access kar sakte hai hamlog
        # basically ham yaha ye bol rahe hai ki upar wali parent class se ye do detail utha kar le aao 
        self.batterysize = batterysize

car1 = ElectricCar("Tesla", "Model S", "100 kWh")
car1.printname()
print(car1.batterysize)