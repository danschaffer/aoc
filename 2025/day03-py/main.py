#!/usr/bin/env python3
import os
import sys
class Day03:
  def __init__(self, contents):
    self.data = []
    if os.path.exists(contents):
      contents = open(contents).readlines()
    for line in contents:
      line = line.strip()
      self.data.append(line)

  def run_part1(self):
    count = 0
    for d in self.data:
      count += self.find_n(d, 2)
    return count

  def run_part2(self):
    count = 0
    for d in self.data:
      count += self.find_n(d, 12)
    return count

  def find_n(self, d, n=2):
    result = ''
    start = 0
    for remaining in range(n, 0, -1):
      end = len(d) - remaining + 1      # leave room for the slots still to fill
      window = d[start:end]
      best = max(window)                # largest digit available
      start += window.index(best) + 1   # leftmost copy of it
      result += best
    return int(result)

def test1():
  assert Day03('').find_n('987654321111111') == 98
  assert Day03('').find_n('811111111111119') == 89
  assert Day03('').find_n('234234234234278') == 78
  assert Day03('').find_n('818181911112111') == 92
  assert Day03('').find_n('987654321111111', 12) == 987654321111
  assert Day03('').find_n('234234234234278', 12) == 434234234278
  assert Day03('').find_n('818181911112111', 12) == 888911112111

def _test1():
  test_day = Day03('./sample.txt')
  assert test_day.run_part1() == 357
  assert test_day.run_part2() == 3121910778619

def _test2():
  test_day = Day03('./input.txt')
  assert test_day.run_part1() == 16993
  assert test_day.run_part2() == 168617068915447

if __name__ == '__main__':
  print("advent of code: day03")
  file = './input.txt'
  if len(sys.argv) > 1:
    file = sys.argv[1]
  day = Day03(file)
  print(f"part 1: {day.run_part1()}")
  print(f"part 2: {day.run_part2()}")
