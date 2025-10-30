"""def add(a,b): #a,b are parameter : placeholder (variable of arguemnts)
    print(a+b)
x = eval(input("Enter the first number: "))
y = eval(input("Enter the second number: "))
add(x,y) #x,y are arguments: the value to passed in a function"""

# return: it is used to return some value of t=he function to the caller, and close the scope. 

"""def add(x, y):
    print("Hello World")
    return x+y
    print("After return") #unreachable code
print(add(15,25))"""

# with arguement and with return
"""def add(num1, num2):
    return num1+num2
print(add(10,15))"""

# with arguement and with-out return
"""def add(num1,num2):
    print(num1+num2)
add(10,15)"""

# with-out arguement and with return
"""def add():
    return 10+15
print(add())"""

# with-out arguement and with-out return
"""def add():
    print(10+15)
add()"""

# recusrion: when a function call it self, inside the same fucntion
"""def factorial(num):
    if (num == 1 or num == 0):
        return 1
    else:
        return num * factorial(num-1)
res = factorial(5)
print(res)"""
    # 5! = 5*4*3*2*1 = 120 => 1! = 1, 0! = 1  (round robbin)
    # 5! = 5* 4!
     #   = 5 * 4 * 3!
     #  and so on....

# scope of the variable
# a = 10
# def show():
#     b = 20
#     print(a) # 10
#     print(b) # 20
# print(a) # 10
# print(b) # error

# how to make a local variable to be treated as global variable
'''def show():
    global a
    a = 10
    print(a)
show()
print(a)'''


# *args & **kwargs
# *args
# def x(*args):
#     print(args)
#     for i in args:
#         print(f"Hello {i}")
# x("Satya","Duduli","Somu")

# **kwargs
# def show(**kwargs):
#     print(kwargs)
#     for k,v in kwargs.items():
#         print(f"{k} = {v}")
# show(name="Satya", role="Trainer", inst="cac")

# self as default
# class Cac:
#     def hello(self):
#         print("Hello",self)
# c = Cac()
# c.hello()


# assigning a function to a variable
# def cac(name):
#     return f"Hello, {name}"
# cac_var = cac
# print(cac_var("Satya"))


# Passing a function as an argument
def talk(word):
    return word.lower()
def shout(word):
    return word.upper()
def scream(func,message):
    return func(message)
print(scream(shout, "We Are Reading Fullstack"))
print(scream(talk, "We Are Reading Fullstack"))


# Returning a function from another function
"""def x():
    def y():
        return "x function"
    return y
func = x()
print(func()) """


# Storing functions in data structure
"""def add(a,b):
    return a+b
def sub(a,b):
    return a-b
opr = {
    "sum" : add,
    "diff" : sub
}
print(opr["sum"](10,5))
print(opr["diff"](10,5))"""


# lamda function
"""add = lambda a,b : a+b
print(add(10,5))"""

"""def mul(n):
    return lambda n1: n1 * n
x = mul(5)
print(x(10))"""