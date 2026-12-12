class Fraction:

    def __init__(self, numerator, denominator):
        self.numerator = numerator
        self.denominator = denominator
 
    def __str__(self):   # printing the fraction in numerator/denominator format, print function will call this method automatically when we try to print the object 
        return f"{self.numerator}/{self.denominator}"
    
    # using dunder methods to perform arithmetic operations on fractions
    def __add__(self, other):
        new_numerator = (self.numerator * other.denominator) + (other.numerator * self.denominator)
        new_denominator = self.denominator * other.denominator
        return Fraction(new_numerator, new_denominator)

    def __sub__(self, other):
        new_numerator = (self.numerator * other.denominator) - (other.numerator * self.denominator)
        new_denominator = self.denominator * other.denominator
        return Fraction(new_numerator, new_denominator)

    def __mul__(self, other):
        new_numerator = self.numerator * other.numerator
        new_denominator = self.denominator * other.denominator
        return Fraction(new_numerator, new_denominator)

    def __truediv__(self, other):
        new_numerator = self.numerator * other.denominator
        new_denominator = self.denominator * other.numerator
        return Fraction(new_numerator, new_denominator)

# Driver code
fraction1 = Fraction(1, 2)
fraction2 = Fraction(1, 4)

print("Fraction 1:", fraction1)
print("Fraction 2:", fraction2)

sum_result = fraction1 + fraction2
print("Sum:", sum_result)

sub_result = fraction1 - fraction2
print("Subtraction:", sub_result)

mul_result = fraction1 * fraction2
print("Multiplication:", mul_result)

div_result = fraction1 / fraction2
print("Division:", div_result)
