class Info:
    @classmethod
    def display(self):
        print("class Method")
    @staticmethod
    def show():
        print("static method")

Info.display()
Info.show()