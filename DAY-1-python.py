# fun pen-cost(num-pens :: Number, message :: String) ->Number:
# doc:"" 
#     new-pens*(0.25 + (len(massage) * 0.02))
# where:
# pen-cost()
#     pen-cost()
# end

'''day 25 section 1 Brian's code'''

def pen_cost(num_pens: int, message: str) -> float:
    '''Total cost for pens: 25¢ each plus 2¢ per message character'''
    return num_pens * (0.25 + (len(message) * 0.02))

import pytest
def test_pen_cost():
    assert pen_cost(1, "hi") == 0.29
    assert pen_cost(10, "smile") == 3.50


def can_drink(age: int) -> str:
    '''Returns whether the person can drink (21 or over)'''
    if age > 21:
        return "good to drink"
    elif age == 21: 
        return "yes"
    else:
        return "can not drink"

import pytests
def test_can_drink() -> None:
    assert can_drink(20) == "can not drink"
    assert can_drink(21) == "yes"
    assert can_drink(22) == "good to drink"
