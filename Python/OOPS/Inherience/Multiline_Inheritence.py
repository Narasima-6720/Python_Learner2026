class A:
    def dis(self):
        print("grand parent class")
class B(A):
    def sh(self):
        print("parent class")
class C(B):
    def mn(self):
        print("child class")

obj=C()
obj.dis()
obj.sh()
obj.mn()