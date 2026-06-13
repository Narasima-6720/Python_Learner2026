class A:
    def mn(self):
        print("mn")

class B(A):
    def ck(self):
        print("ck")

class C(A):
    def dj(self):
        print("dj")


ob=C()
ob.dj()
ob.mn()