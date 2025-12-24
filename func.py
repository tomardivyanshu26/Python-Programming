x=10
def func(a,b):
    global x
    x=11
    return x+b
print(func(x,4))
print(x)