#polymorphism
#operator overloading
class cal:
    def add(self,a=None,b=None,c=None):
        if a!=None and b!=None and c!=None:
            print(a+b+c)
        elif a!=None and b!=None:
            print(a+b)
        elif a!=None:
            print(a)
obj=cal()
obj.add(20,2)

class loki:
    def dayroutine(self,schoole=None,college=None,work=None):
        if schoole!=None and college!=None and work!=None:
            print(schoole,college,work)
        elif schoole!=None and college!=None:
            print(schoole,college)
        elif schoole!=None:
            print(schoole)
obj=loki()
obj.dayroutine("gov schoole","avs engineering college","python devaloper")


#operator overriding
class bala:
    def python(self):
        print("bala is learning python")
class vasanth(bala):
    def python(self):
        print("vasanth is learning python")
class lokesh(vasanth):
    def python(self):
        print("lokesh is learning python")
        super().python()
obj=lokesh()
obj.python()
''
