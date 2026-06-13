class Computer:
    def __init__(self,name,age):
        self.name=name
        self.age=age

    def display(self):
        print(self.name,self.age)


ob=Computer("hari",12)
ob.display()