#1 vazifa 


class Composer:
    count = 0  

    def __init__(self, name, dob, country):
        self.name = name
        self.dob = dob
        self.country = country
        Composer.count += 1



print("Composer.count =", Composer.count)   

c1 = Composer("pardaboyev sardor", 2009, "uzbek")
print("Composer.count =", Composer.count)   

c2 = Composer("ziyoda", 2010, "india")
c3 = Composer("amir", 20009, "uzbek ")

print("Composer.count =", Composer.count)   






