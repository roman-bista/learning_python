
# # *args: variable number of positional arguments
# def fn(*args):
#     print(args)
# fn(1,2,3,4,5,50)

# # **kwargs: variable number of keyword arguments=dictonary
# def print_info(**kwargs):
#     for key, value in kwargs.items():
#         print(f"{key}: {value}")
# def any_fn(**kwargs):
#     print(kwargs)
# any_fn(name="roman",roll="33")


class mul:
    def __init__(self,a,b):
        self.a=a
        self.b=b

    def cal(self):
        return self.a*self.b
    
m=mul(3,3)

print(m.cal())

class a:
    def cal(self,a,b):
        print(a*b)
b=a()
b.cal(3,3)
