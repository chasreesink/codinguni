import math
"""
File:   running_circles.py
Author: Chas Reesink (c.l.reesink@rug.nl)

Description:
    A program that calculates the time and meters that have passed before A and B meet each other exactly at the starting point of the track for the first
time.
"""
a = int(input())
b = int(input())
L = int(input())
x, y = a, b
while y != 0:
    r = x % y
    x, y = y, r
gcd_value = x
lcm = (a // gcd_value) * b
lapsA = lcm // a
lapsB = lcm // b
distA = lapsA * L
distB = lapsB * L
print(lcm, distA, distB)
