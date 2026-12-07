# class Factory:
    # a=12 attribute
    # def fn() method


# class Factory:
#     a=12
#     def hello(self):
#         print("how are you")
#     print("hello how are u i am getting initiated : ") 

# obj=Factory()
# obj.hello()
# print(obj.a)


# class Factoroy:
#     def __init__(self,material,zip,pockets):
#         self.material=material
#         self.zip=zip
#         self.pockets=pockets
#     def show(self):
#         print(f"object details are{self.material}, {self.zip}")

# reebok=Factoroy("leather",3,2)
# addidas=Factoroy("ooon",4.5,3)

# print(reebok.material)
# print(reebok.pockets)
# reebok.show()


"""class atribute"""
# class Room:
#     name="roman" """"this is class atribute"""

#     def __init__(self,age):
#         self.age= age

#     def show(self):
#         print(f"how are you ur age is {self.age}")
# # decorator
#     @classmethod
#     def hello(cls):
#         print("how are u bro ")

#     @staticmethod
#     def static():
#         print("hello")

# obj=Room(12)
# obj.show()
# obj.static()
# obj.hello()


"""inheritance"""
# class factorynepal:
#     a="samanxa"
#     def kastosaman(self):
#         print("sabai xa yrr")

# class jhapakofactory(factorynepal):
#     pass

# obj1=factorynepal()
# obj2=jhapakofactory()
# print(obj2.a) 

# obj2.kastosaman()

"""constructor in inheritance"""
# class Animal:
#     def __init__(self,name):
#         self.name=name

#     def show(self):
#         print(f"hello ur name is {self.name}")

# class Human(Animal):
#     pass

# person1=Human("roman")
# animal1=Animal("cow")
# person1.show()
# animal1.show()



# class Animal:
#     def __init__(self,name):
#         self.name=name

#     def show(self):
#         print(f"hello ur name is {self.name},")

# class Human(Animal):
#     def __init__(self, name,age):
#         super().__init__(name)  # super targeft super class
#         self.age=age
#     def show(self):
#         print(f"hello ur name is {self.age},")
# person1=Human("roman",21)
# animal1=Animal("cow")
# # person1.show()
# animal1.show()


"""multiple two bau inheritance """

# class animal:
#     def __init__(self,name):
#         pass

# class human:
#     def __init__(self,name,age):
#         pass

# class robot(human,animal):
#     name3="charlie123"

# obj=robot()
# print(obj.name1)


"""multilevel inheritance
hjurbau
bau 
ani ma"""

# class factory:
#     def __init__(self,material,zips):
#         self.material=material
#         self.zips=zips
# class bhupalfactory(factory):
#     def __init__(self,material,zips,color):
#         super().__init__(material,zips)
#         self.color=color
# class punefactory(bhupalfactory):
#     def __init__(self, material, zips, color,pockets):
#         super().__init__(material, zips, color)
#         self.pockets=pockets

# obj=punefactory()


"""hierheirchal inheritance one class two child"""