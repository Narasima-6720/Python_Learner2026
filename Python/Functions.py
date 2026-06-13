def hello():
    print("hello world")
    print("thank you")

def add(a,b):
    print("Sum of two numbers: ",(a+b))

hello()
add(2,3)



# Arguments

def cal(a):
    # print(a)
    print(id(a))



a=100
print(id(a))
cal(a)


# Types of Arguments

''' 1.Keyword Arguments
    2.Positional Arguments
    3.Default Arguments
    4.Variable Length Arguments'''

# Positional Arguments

def pos(name,age):
    print(name,age)

pos("Hari",23)

# Keyword Arguments

def kyarg(address,pin):
    print(address,pin)

kyarg(pin=123,address="ATP")

# Default Arguments

def defarg(age,name="reddy"):
    print(name,age)

defarg(12,"MNR")

# Variable Length Arguments

# Args

def args(a,*b):
    print(a)
    print(b)

args(12,1,3,5,2)

# Kwargs

def kwarg(names,**info):
    print(names)
    print(info)

kwarg(12,name="jari",age=12,pin=12234)

# Global Keyword

def gword():
    global age
    age=123
    print(age)

age=23
gword()
print(age)

# Count the names whose length is 5 or more than it
names=["hari","sivareddy","mnrreddy","haroatha"]
count=0
for i in names:
    if len(i)>=5:
        count+=1

print(count)
