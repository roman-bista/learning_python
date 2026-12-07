class animal:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def __str__(self):
        return f"hello how r u and name is{self.name}"
    
    def __add__(self,other):
        return f"your sum age are {self.age+other.age}"
    
obj=animal("lion",12)
obj2=animal("dolphin",14)

print(obj+obj2)