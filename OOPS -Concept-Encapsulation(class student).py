class student:
    def __init__(self, name, age, city):
         self.name = name
         self._age = age
         self.__city = city
    
    def show(self):
        print(self.name)
        print(self._age)
        
    def get_city(self):
        print(self.__city)
    def set_city(self, city2 ):
        self.__city = city2 
s = student("anjali", 21, "ku")
s.show()
s.get_city()
s.set_city("hyd")
s.get_city()