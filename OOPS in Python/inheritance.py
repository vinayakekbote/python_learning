class Car:
    def start(self):
        print("car started")

    def stop(self):
        print("car stoped")

class CarYard(Car):
    print("This is car yard")

car = CarYard()
car.start()