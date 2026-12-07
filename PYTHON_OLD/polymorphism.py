class Animal:
    def show(self):
        print("hellow i am roman")


class Human(Animal):
    def show(self):
        print("how are you")

obj=Human()
obj2=Animal()
obj.show()