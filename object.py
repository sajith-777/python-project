class Laptop:
    def __init__(self):
        print("constructor is calling")
    windows_version=11
    def performance(self):
        print("Good")
    def storage(self):
        print("High")
hp=Laptop()
hp.windows_version=11
print(hp.windows_version)
hp.performance()
hp.storage()
dell=Laptop()
dell.windows_version=55
print(dell.windows_version)
dell.performance()
dell.storage()
lenova=Laptop()
lenova.windows_version=11
print(lenova.windows_version)
lenova.performance()
lenova.storage()