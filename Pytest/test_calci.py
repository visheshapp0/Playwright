from main import calci1
import pytest

def test_add():
    assert calci1.addTwoNum(2,4) == 6, "Expected Result should be 6"

def test_mul():
    assert calci1.mulTwoNum(2,4)==8, "Expected multiple of 2 and 4 8"
def test_sub():
    assert calci1.subTwoNum(4,2)==2, "Expected subtraction of 4 and 2 are 2"

def test_div():
    assert calci1.divTwoNum(4,2)==2, "Expected div of 4 and 2 are 2"

def test_add_invalid_input():
    with pytest.raises(TypeError):
        calci1.addTwoNum("a", 2)

def test_Zero_Div():
    with pytest.raises(ZeroDivisionError,match="division by zero"):
        calci1.divTwoNum(10,0)