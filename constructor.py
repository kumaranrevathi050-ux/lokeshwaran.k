#constructor
class demo:
    global name
    def __init__(self):
        self.name="python"
        print('hi')
class demo1(demo):
    def fun2(self):
        print(self.name)
x=demo()
y=demo1()
y.fun2()


class demo:
    def __init__(self):
        print("i am in constructor")
    def __del__(self):
        print("deleted")
demo()
del demo
demo()

