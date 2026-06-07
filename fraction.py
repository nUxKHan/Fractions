class Fraction:
    def __init__(self,n ,d=1):
        self.num=n
        self.denum=d
        # print("1")
        if self.denum==0:
            raise ValueError("Undefined : Causes Infinity")
        elif self.num==0:
            self.denum=1

    def __str__(self):
        if self.denum==1:
            return f"{self.num}"
        else:
            return f"{self.num}/{self.denum}"

    
    def __add__(self, other):
        new_num=self.num*other.denum + self.denum*other.num
        new_denum=self.denum*other.denum
        #print ("2")
        return Fraction(new_num, new_denum)

    def __sub__(self, other):
        new_num=self.num*other.denum - self.denum*other.num
        new_denum=self.denum*other.denum
        return Fraction(new_num, new_denum)
    
    def __mul__(self, other):
        new_num=self.num*other.num
        new_denum=self.denum*other.denum
        return Fraction(new_num, new_denum)
    
    def __truediv__(self, other):
        new_num=self.num*other.denum
        new_denum=self.denum*other.num
        return Fraction(new_num, new_denum)
    
    def simplify(self):
        def gcd(a, b):
            if b == 0:
                return a
            else:
                return gcd(b, a % b)
        
        common_divisor = gcd(self.num, self.denum)
        self.num //= common_divisor
        self.denum //= common_divisor
        return self