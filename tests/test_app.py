import pytest 

from app import add, divide

def test_add():
	assert add(10, 5) == 15

def test_divide_by_zero():
	with pytest.raises(ValueError):
		divide(10, 0)
