#!/usr/bin/env python3
import sys
class Day01:
  def __init__(self, file):
    self.data = {}
    for line in open(file).readlines():
      value = int(line.strip())
      if value in self.data:
        self.data[value] += 1
      else:
        self.data[value] = 1

  def run_part1(self):
    sorted_data = d = dict(sorted(self.data.items(), key=lambda kv: kv[1], reverse=True))
    k = list(sorted_data.keys())
    return k[0] * k[1] * k[2]

  def run_part2(self):
    sorted_data = d = dict(sorted(self.data.items(), key=lambda kv: kv[1]))
    k = list(sorted_data.keys())
    return k[0] * k[1] * k[2]

def test1():
  test_day = Day01('./sample.txt')
  assert test_day.run_part1() == 186276
  assert test_day.run_part2() == 193050

def test2():
  test_day = Day01('./input.txt')
  assert test_day.run_part1() == 20065374
  assert test_day.run_part2() == 226130328

if __name__ == '__main__':
  print("advent of code: day01")
  file = './input.txt'
  if len(sys.argv) > 1:
    file = sys.argv[1]
  day = Day01(file)
  print(f"part 1: {day.run_part1()}")
  print(f"part 2: {day.run_part2()}")
