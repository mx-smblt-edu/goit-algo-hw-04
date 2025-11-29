from insertion_sort import insertion_sort


def test_insertion_sort():
    actual = [6, 2, 4, 8, 1, 7, 10, 5, 9, 3]
    expected = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    result = insertion_sort(actual)

    assert result == expected
