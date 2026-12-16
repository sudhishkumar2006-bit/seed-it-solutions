"""
Problem: Q0.10 - Check Odd or Even Number
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-16
Language: python
"""

import sys, json, math, collections, itertools, heapq, bisect, functools
from functools import reduce
from typing import *

import sys

def main():
    n=int(input())
    if n% 2==0:
      print("Even")
    else:
      print("Odd")
    pass

if __name__ == '__main__':
    main()
