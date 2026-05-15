class Vehicle:
    def __init__(self,name,maxspeed,mileage):
        self.name = name
        self.maxspeed = maxspeed
        self.mileage = mileage
class Bus(Vehicle):
    def display(self):
      print(self.name)
ob = Bus("Volvo",89,87)
print(ob.name)
                