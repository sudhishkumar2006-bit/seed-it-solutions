"""
Problem: Q0.269 - Most Frequent Character in String
Category: General
Difficulty: Easy
Level: Level 1
Platform: SEED-IT Platform (https://seedit.site)
Date Solved: 2026-12-25
Language: python
"""

import sys, json, math, collections, itertools, heapq, bisect, functools
from functools import reduce
from typing import *

import sys
def main():
    text= input()
    max_char= ""
    max_count= 0
    counts= {}
    for ch in text:
      if ch != " ":
        counts[ch]= counts.get(ch,0) +1
    for ch, count in counts.items():
      if count>max_count:
        max_count= count
        max_char = ch
    print(f"{max_char}:{max_count}")
    pass

if __name__ == '__main__':
    main()
