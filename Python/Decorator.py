a=2
b=4
def div(a,b):
    print(a/b)

def decorator(func):
    def inner(a,b):
        if a<b:
            a,b=b,a
        return func(a,b)
    return inner

div1=decorator(div)
div1(a,b)


