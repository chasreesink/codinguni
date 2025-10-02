"""
File:   collision_check.py
Author: Chas Reesink (c.l.reesink@student.rug.nl)

Description:
    This program checks if there is a collision between certain objects.
"""
def collision_check():
    t = float(input())
    l = float(input())
    b = float(input())
    r = float(input())
    x = float(input())
    y = float(input())
    R = float(input())
    if x < l:
        closest_x = l
    elif x > r:
        closest_x = r
    else:
        closest_x = x
    if y < b:
            closest_y = b
    elif y > t:
        closest_y = t
    else:
        closest_y = y
    dx = x - closest_x
    dy = y - closest_y
    distance_squared = dx * dx + dy * dy
    if distance_squared <= R*R:
        print("COLLISION")
    else:
        print("MISS")
collision_check()