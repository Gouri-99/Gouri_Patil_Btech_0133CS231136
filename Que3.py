
class Father:
    def property(self):
        print("Father's property")
    def business(self)    :
        print("Father owns a business")

class Son(Father):
    def study(self):
        print("Son is studying ")

class Daughter(Father):
    def dance(self):
        print("Daughter is studying")

class Grandchild(Son, Daughter):
    def gaming(self):
        print("Grandchild is gaming")

g = Grandchild()
g.business()
g.dance()
g.study()
g.gaming()                

           