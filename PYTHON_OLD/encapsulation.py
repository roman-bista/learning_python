"""wraping of data into a single unit and providing a security
by using modifiers :

public:simple

protected:_ no use case in python

private: it cannot be accessed from outside of claas only form inside the class where it is defined
__ double underscore

"""
class roman:
    __a="ROMAN"
    def show(self):
        print(roman.__a)    
obj=roman()
obj.show() 