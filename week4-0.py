'''
def linear(x):
    m = 2
    c = 0
    y = m*x + c 
    return y

x = 10

def just_print_it(x):
    print(f"Hi I am {x}")


def jsut_print_without_input():
    print(f"Hi")

just_print_it("Austin")    
y = linear(5)
print(y)
'''

def add(x,y):
    return x + y

add = lambda x, y: x + y
linear = lambda x: 10*x+2
print(add(1, 2))
print(linear(3))


