class Outer:
    def out(self):
        print("I am outer class")
    class Inner:
        def out(self):
            print("I am Inner class")

ob=Outer.Inner()
ob.out()
