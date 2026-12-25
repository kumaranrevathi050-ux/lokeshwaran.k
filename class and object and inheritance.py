#class and object
class demo:
    def details(self):
        print("i am loki\nfrom kannankurichi")
    def add (self):
        print(22)
obj=demo()
obj.details()
obj.add()
        
class animal:
    def eat (self,food):
        print(food)
        color=str(input('white'))
        print(color)
cat=animal()
cat.eat("fish")

#single inheritance
class parent:
    def parentf(self):
        print("i am in parent class")
class child(parent):
    def childf(self):
        print("i am in child class")
obj=child()
obj.parentf()
obj.childf()

#multilevel inheritance
class grandpa:
    def grandpaf(self):
        print("i am in grandpa class")
class parent(grandpa):
    def parentf(self):
        print("i am in parent class")
class child(parent):
    def childf(self):
        print("i am in child class")
obj=child()
obj.grandpaf()
obj.parentf()
obj.childf()

#multiple  inheritance
class father:
    def kumar(self):
        print('i am in kumar class')
class mother():
    def revathi(self):
        print('i am in revathi class')
class child(father,mother):
    def lokesh(self):
        print('i am in lokesh class')
obj=child()
obj.kumar()
obj.revathi()
obj.lokesh()


#Hybrid inheritance
class grandpa():
    def fun(self):
        print('i am a grandpa class')
class father(grandpa):
    def fun1(self):
        print('i am a father class')
class son(grandpa):
    def fun2(self):
        print('i am a son class')
class child(father,grandpa):
    def fun3(self):
        print('i am a child class')
x=child()
x.fun()
y=son()
y.fun2()
x.fun3()
    









