"""decorator: """

# def greet(fc):
#     def wrapper():
#         print("good morning")
#         fc()
#         print("thanks for waiting")
#     return wrapper



# @greet
# def hello():
#     print("hello welcome")

# hello()


"""dedorator with args and kwargs"""
def deocrate(fx):
    def wrapper(*args,**kwargs):
        print("addition to number are:")
        fx(*args,**kwargs)
        print("thank you")
    return wrapper

@deocrate
def add(a,b):
    print(f"your total is {a+b}")

add(2,3)