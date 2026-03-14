class calculator2:
    def __init__(self,num1):
        self.num1=num1


    def show(self):
        b=1
        for i in range(10):
            result=self.num1*b
            print(f"{self.num1}x{b} = {result}")
            b=b+1

    B=calculator2(4)
    B.show()
