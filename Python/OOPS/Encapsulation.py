class Info:
    # def __init__(self):
    #     self.name="NARASIMHA"
    # def __init__(self):
    #     self._name="NARASIMHA"
    def __init__(self):
        self.__name="NARASIMHA"
    def getvalue(self):
        return self.__name

obj=Info()
print(obj.getvalue())