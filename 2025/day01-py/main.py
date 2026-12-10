#!/usr/bin/env python3
import os
import sys
class Day01:
  def __init__(self, contents):
    self.data = []
    if os.path.exists(contents):
      contents = open(contents).readlines()
    for line in contents:
      line = line.strip()
      self.data.append(line)


  def run_part1(self):
    count = 0
    pos = 50
    for instr in self.data:
      dir = instr[0]
      if dir == "L":
        step = -1
      else:
        step = 1
      amount = int(instr[1:])
      for _ in range(amount):
        pos += step
        if pos > 99:
          pos = 0
        if pos < 0:
          pos = 99
      if pos == 0:
        count += 1
    return count

  def run_part2(self):
    count = 0
    pos = 50
    for instr in self.data:
      dir = instr[0]
      if dir == "L":
        step = -1
      else:
        step = 1
      amount = int(instr[1:])
      for _ in range(amount):
        pos += step
        if pos > 99:
          pos = 0
        if pos < 0:
          pos = 99
        if pos == 0:
          count += 1
    return count


def test1():
  test_day = Day01('./sample.txt')
  assert test_day.run_part1() == 3
  assert test_day.run_part2() == 6

def test2():
  test_day = Day01('./input.txt')
  assert test_day.run_part1() == 1011
  assert test_day.run_part2() == 5937

if __name__ == '__main__':
  print("advent of code: day01")
  file = './input.txt'
  if len(sys.argv) > 1:
    file = sys.argv[1]
  day = Day01(file)
  print(f"part 1: {day.run_part1()}")
  print(f"part 2: {day.run_part2()}")
