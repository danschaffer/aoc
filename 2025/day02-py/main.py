#!/usr/bin/env python3
import os
import sys
class Day02:
  def __init__(self, contents):
    if os.path.exists(contents):
      contents = open(contents).read()
    self.data = contents.strip().split(',')

  def run_part1(self):
    result = 0
    for part in self.data:
      parts = part.split('-')
      result += self.invalid_ids(parts[0], parts[1])
    return result
  
  def run_part2(self):
    result = 0
    for part in self.data:
      parts = part.split('-')
      result += self.invalid_ids_part2(parts[0], parts[1])
    return result

  def is_double(self, s):
    s = str(int(s))
    if len(s) % 2 != 0:
      return False
    return s[0:len(s)//2] == s[len(s)//2:]

  def is_triple(self, s):
    s = str(int(s))
    if len(s) % 3 != 0:
      return False
    n = len(s) // 3
    return s[0:n] == s[n:n*2] == s[n*2:]

  def is_quad(self, s):
    s = str(int(s))
    if len(s) % 4 != 0:
      return False
    n = len(s) // 4
    return s[0:n] == s[n:n*2] == s[n*2:n*3] == s[n*3:]

  def is_5(self, s):
    s = str(int(s))
    if len(s) % 5 != 0:
      return False
    n = len(s) // 5
    return s[0:n] == s[n:n*2] == s[n*2:n*3] == s[n*3:n*4] == s[n*4:]

  def is_6(self, s):
    s = str(int(s))
    if len(s) % 6 != 0:
      return False
    n = len(s) // 6
    return s[0:n] == s[n:n*2] == s[n*2:n*3] == s[n*3:n*4] == s[n*4:n*5] == s[n*5:]

  def is_7(self, s):
    s = str(int(s))
    if len(s) % 7 != 0:
      return False
    n = len(s) // 7
    return s[0:n] == s[n:n*2] == s[n*2:n*3] == s[n*3:n*4] == s[n*4:n*5] == s[n*5:n*6] == s[n*6:]

  def is_8(self, s):
    s = str(int(s))
    if len(s) % 8 != 0:
      return False
    n = len(s) // 8
    return s[0:n] == s[n:n*2] == s[n*2:n*3] == s[n*3:n*4] == s[n*4:n*5] == s[n*5:n*6] == s[n*6:n*7] == s[n*7:]

  def invalid_ids(self, start, end):
    count = 0
    _start = int(start)
    _end = int(end)
    for i in range(_start, _end+1):
      if self.is_double(i):
        count += i
    return count

  def invalid_ids_part2(self, start, end):
    count = 0
    _start = int(start)
    _end = int(end)
    for i in range(_start, _end+1):
      if self.is_double(i) or self.is_triple(i) or self.is_quad(i) or self.is_5(i) or self.is_6(i) or self.is_7(i) or self.is_8(i):
        count += i
    return count

def test1():
  test_day = Day02('').is_double('11') == True
  test_day = Day02('').is_double('0101') == False
  test_day = Day02('').is_double('123123') == True
  test_day = Day02('').is_double('1234123') == False
  test_day = Day02('').is_triple('123123123') == True
  test_day = Day02('').is_triple('1231231231') == False

def _test2():
  test_day = Day02('./sample.txt')
  assert test_day.run_part1() == 1227775554
  assert test_day.run_part2() == 4174379265

def _test3():
  test_day = Day02('./input.txt')
  assert test_day.run_part1() == 34826702005
  assert test_day.run_part2() == -1

if __name__ == '__main__':
  print("advent of code: day02")
  file = './input.txt'
  if len(sys.argv) > 1:
    file = sys.argv[1]
  day = Day02(file)
  print(f"part 1: {day.run_part1()}")
  print(f"part 2: {day.run_part2()}")
