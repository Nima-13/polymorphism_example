# polymorphism means Same name, but different forms of work

class Dog:
    def speaks(self):
        print('bow')
class Cat:
    def speaks(self):
        print('meow')

d=Dog()
c=Cat()

d.speaks()
c.speaks()


# TWO types of polymorphism :
# 1.Compile-time Polymorphism 
# 2.Runtime Polymorphism 

# 1.Compile-time Polymorphism overloading
# Same method add() irukku, but different number of arguments kudutha different result varudhu.
class Cal:
    def add(self,a,b=0,c=0):
        return a+b+c
c=Cal()
print(c.add(1,1,1))
print(c.add(1,1))
print(c.add(1))




# 2.Runtime Polymorphism overriding
# Same method name, but child class redefine pannum.

class Parent:
    def sound(self):
        return 'hello'
class Child(Parent):
    def sound(self):
        return 'wow'
    
p=Parent()
c=Child()

print(p.sound())
print(c.sound())
    



