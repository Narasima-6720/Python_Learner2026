lst=[1,2,3,4,5,6]
n=len(lst)
for i in range(n//2):
    tmp=lst[i]
    lst[i]=lst[n-i-1]
    lst[n-i-1]=tmp

print(lst)

from numpy import *
ar=array([[1,2,3],[4,5,6]])
print(ar)
print(ar.shape)
print(ar.dtype)
newar=ar.flatten()
print(newar)

my_reshap_arr=newar.reshape(2,3)
print(my_reshap_arr)
print(diagonal(ar))
print(ar.min())
print(ar.max())