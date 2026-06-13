class A:
    def mnr(self):
        print("a class")

class B:
    def reddy(self):
        print("b class")

class C(A,B):
    def hr(self):
        print("c class")

ob=C()
ob.hr()
ob.mnr()
ob.reddy()