from abc import ABC,abstractmethod
class abstract(ABC):

    @abstractmethod
    def perimeter(self):
        pass

    
    @abstractmethod
    def area(self):
        pass



class square(abstract):
    def __init__(self,side):
        self.side=side

class circle(abstract):
    def __init__(self,radius):
        self.radius=radius

    def perimeter(self):
        print("i have created")
    def area(self):
        print("i have created this")


obj=circle(3)
obj2=square(4)