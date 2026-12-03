import math
class Fraction:
    def __init__(self,n,d):
        
        self.numerator = n
        self.demo = d
    def __str__(self):
        return f"{self.numerator}/{self.demo}"
    def __add__(self, other):

        numerator = self.numerator*other.demo + other.numerator*self.demo
        demomeretor= self.demo*other.demo
        return Fraction(numerator,demomeretor)

    def __sub__(self, other):
    
            numerator = self.numerator*other.demo - other.numerator*self.demo
            demomeretor= self.demo*other.demo
            return Fraction(numerator,demomeretor)
    def __mul__(self, other):
    
            numerator = self.numerator*other.numerator
            demomeretor= self.demo*other.demo
            return Fraction(numerator,demomeretor)
    def __truediv__(self, other):
    
            numerator = other.numerator*self.demo
            demomeretor= self.numerator*other.demo
            return Fraction(numerator,demomeretor)
    def comonfactor(self,other):
          comon_divisor = math.gcd(self.numerator,self.demo)
          new_numerator = self.numerator// comon_divisor
          new_demo = self.demo// comon_divisor
          return Fraction(new_numerator,new_demo)
x = Fraction(4,4)
y = Fraction(5,5)
print(x+y)
print(x-y)
print(x*y)
print(x/y)
d = Fraction.comonfactor(x,y)
print(d)