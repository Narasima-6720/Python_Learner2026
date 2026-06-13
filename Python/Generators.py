def counter():
    for i in range(10):
        if i%2==0:
            yield i
res=counter()
for i in res:
    print(i)
