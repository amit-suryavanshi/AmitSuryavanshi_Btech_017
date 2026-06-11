class Father:
    def property(self):
        print ("Father has property")

    def business(self):
        print("Father has Business")



class Son(Father):
    def study(self):
        print("Son is Studying")



class Daughter(Father):
    def sing(self):
        print("Daughter is singing")



class GrandChild(Son,Daughter):
    def crying(self):
        print("GrandChlid is crying")


gc = GrandChild()
gc.property()
gc.business()
gc.study()
gc.sing()
gc.crying()


