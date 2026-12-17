"""
Problem: Q0.13 - Area of a Circle
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-17
Language: python
"""

import sys, json, math, collections, itertools, heapq, bisect, functools
from functools import reduce
from typing import *

import sys

def main():
    r= float(input())
    area= 3.14*r*r
    print(f"{area:.2f}")
    pass

if __name__ == '__main__':
    main()
