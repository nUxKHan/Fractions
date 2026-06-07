Fraction Class (Python)

This project provides a simple and clean implementation of a Fraction (Rational Number) class in Python. It allows you to represent fractions and perform basic arithmetic operations such as addition, subtraction, multiplication, and division. The class also supports fraction simplification using the Greatest Common Divisor (GCD) method.

Features
Create fractions using numerator and denominator
Automatic handling of invalid fractions (e.g., denominator = 0 raises an error)
Simplifies fractions using GCD logic
Supports arithmetic operations:
Addition (+)
Subtraction (−)
Multiplication (×)
Division (÷)
Clean string representation for easy output
How It Works

Each fraction is stored internally using two values: num (numerator) and denum (denominator). The class ensures that invalid cases are handled properly, such as preventing division by zero. If the numerator is zero, the fraction is normalized to 0/1.

Arithmetic operations are overloaded using Python’s magic methods:

__add__ for addition
__sub__ for subtraction
__mul__ for multiplication
__truediv__ for division

Each operation returns a new Fraction object, keeping the original values unchanged.

The simplify() method reduces fractions to their lowest form using a recursive GCD function. This ensures results are always in simplest form when called.

Example Usage
f1 = Fraction(2, 4)
f2 = Fraction(1, 3)

result = f1 + f2
print(result)  # Output: 10/12 (can be simplified further)
Purpose

This project is designed for learning object-oriented programming (OOP) in Python. It demonstrates operator overloading, class design, and basic number theory (GCD). It can also be used as a foundation for more advanced mathematical classes or libraries.

Feel free to extend this project by adding comparisons, decimal conversion, or advanced simplification features.
