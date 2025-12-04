from utils import arrs


def test_get():
    assert arrs.get([1, 2, 3], 1, "test") == 2
    assert arrs.get([], 0, "test") == "test"

def test_slice():
    assert arrs.my_slice([1, 2, 3], 1) == [2, 3]
    assert arrs.my_slice([1, 2, 3], -1, 3) == [3]
    assert arrs.my_slice([1, 2, 3], -10, -5) == []
    result = arrs.my_slice([])
    assert result == []