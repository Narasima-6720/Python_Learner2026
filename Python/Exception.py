a=4
b=0
try:
    c=a/b
except Exception as e:
    print("The exception is",e)
finally:
    print("successfully executed")