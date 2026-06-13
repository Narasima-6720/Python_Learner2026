lst=[1,2,4,5,6,3]
it=iter(lst)
while True:
    try:
        print(next(it))
    except StopIteration:
        break

