#!/usr/bin/env python3
import sys
import os
class Day02:
  def __init__(self, file):
    self.distances = {
      'ro': 1,
      'ry': 2,
      'rg': 3,
      'rb': 4,
      'rv': 5,
      'rr': 6,
      'oy': 1,
      'og': 2,
      'ob': 3,
      'ov': 4,
      'or': 5,
      'oo': 6,
      'yg': 1,
      'yb': 2,
      'yv': 3,
      'yr': 4,
      'yo': 5,
      'yy': 6,
      'gb': 1,
      'gv': 2,
      'gr': 3,
      'go': 4,
      'gy': 5,
      'gg': 6,
      'bv': 1,
      'br': 2,
      'bo': 3,
      'by': 4,
      'bg': 5,
      'bb': 6, 
      'vr': 1,
      'vo': 2,
      'vy': 3,
      'vg': 4,
      'vb': 5,
      'vv': 6
    }
    if os.path.exists(file):
      self.data = open(file).read().strip()
    else:
      self.data = file
    self.amounts = {
      'r': 0,
      'o': 0,
      'y': 0,
      'g': 0,
      'b': 0,
      'v': 0
    }
    for s in self.data:
      self.amounts[s] += 1

  def find_next(self, s):
    highest = 0
    move = ''
    for first in self.amounts.keys():
      if self.amounts[first] > 0 and self.distances[s+first] > highest:
        move = first
        highest = self.distances[s+first]
    return highest, move

  def get_total(self):
    total = 0
    for s in self.amounts.keys():
      total += self.amounts[s]
    return total
  
  def run_part1(self):
    current = 'r'
    dist = 0
    for next in self.data:
      dist += self.distances[current + next]
      current = next
    return dist

  def run_part2(self):
    current = 'r'
    dist = 0
    while self.get_total() > 0:
      highest, move = self.find_next(current)
      dist += highest
      self.amounts[move] -= 1
      current = move
    return dist

def test1():
  test_day = Day02('obbvb')
  assert test_day.run_part1() == 16

def test2():
  test_day = Day02('roygbv')
  assert test_day.run_part1() == 11

def test3():
  test_day = Day02('vbgyor')
  assert test_day.run_part1() == 30

def test4():
  test_day = Day02('vvvvvv')
  assert test_day.run_part1() == 35

def test5():
  test_day = Day02('rybryb')
  assert test_day.run_part2() == 32

def test6():
  test_day = Day02('vrvbvg')
  assert test_day.run_part2() == 33

def test7():
  test_day = Day02('groovyyoyo')
  assert test_day.run_part2() == 55

def test8():
  test_day = Day02('roygbvroygbvroygbv')
  assert test_day.run_part2() == 103

def test9():
  test_day = Day02('./input.txt')
  assert test_day.run_part1() == 3756
  assert test_day.run_part2() == 6247

if __name__ == '__main__':
  print("advent of code: day02")
  file = './input.txt'
  if len(sys.argv) > 1:
    file = sys.argv[1]
  day = Day02(file)
  print(f"part 1: {day.run_part1()}")
  print(f"part 2: {day.run_part2()}")
