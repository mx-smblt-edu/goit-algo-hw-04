from merge_sort import merge_sort


def test_merge_sort():
    actual = [6, 2, 4, 8, 1, 7, 10, 5, 9, 3]
    expected = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    result = merge_sort(actual)

    assert result == expected
