"""
Problem: Q0.18 - Format Float with Variable Precision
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
    parts = input().split()
    val = float(parts[0]) 
    k = int(parts[1])
    print(f"{val:.{k}f}")
    pass

if __name__ == '__main__':
    main()
