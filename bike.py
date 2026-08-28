class bike:
    def __init__(self,no_of_wheels,no_of_airbags,no_of_seats):
        self.no_of_wheels=no_of_wheels
        self.no_of_airbags=no_of_airbags
        self.no_of_seats=no_of_seats
    def mileage(self):
        print("better")
    def speed(self):
        print("High")
bmw=bike(4,5,6)
print(bmw.no_of_wheels,bmw.no_of_airbags,bmw.no_of_seats)
bmw.speed()
rr=bike(4,4,6)
print(rr.no_of_wheels,rr.no_of_airbags,rr.no_of_seats)
rr.mileage()