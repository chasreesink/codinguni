import math
"""
File:   wallpapering.py
Author: Chas Reesink (c.l.reesink@student.rug.nl)

Description: A simple program that calculates how many tiles would fit inside a certain wallpaper.
"""
def wallpapering():
    f = {}
    f[5] = 2
    f[10] = 8
    N = int(input())  # divisible by 5
    # f[n] = 2 * f[n - 5] + 2 * f[n - 10]
    for length in range(15, N+1, 5):
        f[length] = 2 * f[length - 5] + 4 * f[length - 10]
    print(f[N])
wallpapering()
