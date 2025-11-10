# def add(num1: int, num2) -> int:
#   return num1 + num2

# result: str = add(3, 'hi')

# def func() -> int:
#   pass
# def another_func() -> str:
  
import pytest
def test_pen_cost():
    assert pen_cost(1,"hi") == 0.29
    assert pen_cost(10, "smile") == 3.50