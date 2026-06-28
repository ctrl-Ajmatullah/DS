import math

class Point:
    def __init__(self, a=0,b=0):
        self.x = a
        self.y = b
        
    def translate(self, deltax, deltay):
        self.x += deltax
        self.y += deltay
        
    def odistance(self):
        return math.sqrt(self.x**2+self.y**2)
    
    def __str__(self):
        return ('('+str(self.x)+','+str(self.y)+')')
    
    def __add__(self,p):
        return(Point(self.x + p.x, self.y + p.y))
    
p = Point(2,3)
q = Point(3,5)
print(f"The value of p+q is {p+q}")
p.translate(1,1)
print(f"The distance of point {p} from origin is {p.odistance()}")

        
        