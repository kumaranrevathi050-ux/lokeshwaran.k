#Abstraction
from abc import ABC, abstractmethod
class demo(ABC):
    @abstractmethod
    def hi(self):
        print("hi")
class fun(demo):
    def hi(self):
        print("hello")
        super().hi()
obj=fun()
obj.hi()

#Abstract class
from abc import ABC, abstractmethod
class shape(ABC):
    @abstractmethod
    def area(self):
        pass
    @abstractmethod
    def perimeter(self):
        pass
class rectangle(shape):
    def __init__(self,length,width):
        self.length=length
        self.width=width
    def area(self):
        return self.length*self.width
    def perimeter(self):
        return 2 *(self.length+self.width)
rect=rectangle(5,5)
print("area:",rect.area())
print("perimeter:",rect.perimeter())

#Encapulation
class details:
    def atm(self,name,accno,pin):
        self.__pin=pin
        self._accno=accno
        self.name=name
class loki(details):
    def show(self):
        print(self.name)
        print(self._accno)
        print(self.__pin)
    def setpin(self,pin):
        self.pin=pin
    def getpin(self):
        print(self.pin)
obj=loki()
obj.atm('abc',121212,1234)
#obj.show()
print(obj.name)
print(obj._accno)
obj.setpin(9090)
obj.getpin()
