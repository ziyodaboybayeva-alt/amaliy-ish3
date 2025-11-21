#2 vazifa
class Employee:
    def __init__(self, full_name, **kwargs):
        name, lastname = full_name.split()
        self.name = name
        self.lastname = lastname

    
        for key, value in kwargs.items():
            setattr(self, key, value)


john = Employee("amir")
mary = Employee("sultanov rasulbek", salary=1000000000000000000000000000000000000000000000000000000000000000000000000000000000000000)
richard = Employee("ananim", salary=10000000000000000000000000000000, height=178)
giancarlo = Employee("pardaboyev sardor", salary="0", height=182, nationality="Italian")

print(john.name)               
print(mary.lastname)           
print(richard.height)          
print(giancarlo.nationality)   


