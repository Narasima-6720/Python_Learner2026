from abc import ABC,abstractmethod

class Abs(ABC):
    @abstractmethod
    def show(self):
        pass

class Out(Abs):
    def show(self):
        print("I am going")

obj=Out()
obj.show()