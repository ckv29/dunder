from functools import total_ordering

@total_ordering
class Millimetr:
    label = 'mm'
    ratio = 1

    def __hash__(self):
        return hash(self.as_millimetrs(self._value))

    def __eq__(self, other):
        return self.as_millimetrs(self._value) == other.as_millimetrs(self._value)

    def __le__(self,other):
        return self.as_millimetrs(self._value) <= other.as_millimetrs(other._value)
   
    def __int__(self):
        return int(self.as_millimetrs(self._value))
    
    def __float__(self):
        return float(self.as_millimetrs(self._value))

    def as_millimetrs(self,value):
        return self.ratio*value    

    def __init__(self,value):
        if type(value) == int:
            value = float(value)            
        elif type(value) in [Centimetr,Meter,Inch]:
            value = value.as_millimetrs(value._value)/self.ratio
        elif type(value) != float:
            print(f'Тип данных {type(value)} не поддерживается!')     
        self._value = value
        
    def __add__(self,other):
        new_val = (self.as_millimetrs(self._value) + other.as_millimetrs(other._value))/self.ratio
        return self.__class__(new_val)
    
    def __sub__(self,other):
        new_val = (self.as_millimetrs(self._value) - other.as_millimetrs(other._value))/self.ratio
        return self.__class__(new_val)

    def __mul__(self,factor):
        new_val = (self.as_millimetrs(self._value) * factor)/self.ratio 
        return self.__class__(new_val)

    def __truediv__(self,factor):
        new_val = (self.as_millimetrs(self._value) / factor)/self.ratio 
        return self.__class__(new_val)

    def __repr__(self):
        return f'{self.label}({self._value})'

    

class Centimetr(Millimetr):
    label = 'cm'
    ratio = 10    


class Meter(Millimetr):
    label = 'm'
    ratio = 1000


class Inch(Millimetr):
    label = 'in'
    ratio = 25.4


a=Millimetr(10)
print(a.__repr__()) 
b=Meter(2)
print(b.__repr__())
c=Centimetr(b)
print(c.__repr__())
d=a.__add__(b)
print('Add : ' + d.__repr__())
e=b.__sub__(c)
print('Sup : ' + e.__repr__())
g=a.__mul__(2)
print('Mul : ' + g.__repr__())
e=a.__truediv__(4)
print('Div : ' + e.__repr__())
print('eq равных : ')
print(b.__eq__(c))

print('eq неравных : ')
print(b.__eq__(d))
print('le верно :')
print(e.__le__(d))
print('le неверно :')
print(d.__le__(e))
print('Hash :')
print(a.__hash__())
print('int :')
print(e.__int__())
print('float :')
print(d.__float__())

