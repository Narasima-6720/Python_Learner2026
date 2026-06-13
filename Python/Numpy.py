# from numpy import *
# ar=array([[1,2,3,4],[5,6,7,8]])
# print(ar)
# print(ar.shape)
# print(ar.dtype)

from numpy import *
# Shallow copy
# ar1=array([1,2,4])
# ar2=ar1.view()
# ar1[0]=100
# print(ar1)
# print(ar2)
# print(id(ar1))
# print(id(ar2))

#Deep Copy
ar1=array([1,2,4])
ar2=ar1.copy()
ar1[0]=100
print(ar1)
print(ar2)
print(id(ar1))
print(id(ar2))
