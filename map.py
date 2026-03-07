def mat_map(func, mat):
    return list(map(lambda row: list(map(func, row)), mat))


# n-dimensional map function
def n_map(func, array, distotion):
    # for map function
    if distotion == 1:
        return list(map(func, array))
    # for map function    if distotion > 1:
    return list(map(lambda x: n_map(func, x, distotion - 1), array))


# test
if __name__ == "__main__":
    mat = [[1, 2], [3, 4]]
    print(mat_map(lambda x: x * 2, mat))
    # Output: [[2, 4], [6, 8]]

    nested_array = [[[1, 2], [3, 4]], [[5, 6], [7, 8]]]
    # Output: [[[2, 4], [6, 8]], [[10, 12], [14, 16]]]
    print(n_map(lambda x: x * 2, nested_array, 3))
