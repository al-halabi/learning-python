from learning_python import stats


if __name__ == "__main__":
    num_lsts = [
        [],
        [1, 2, 3, 4, 5],
        [5, 1, 3],
        [4, 1, 3, 2],
        [7],
        [-2, -8, 0]
    ]
    for num_lst in num_lsts:
        try:        
            print(stats.average(num_lst))
            print(stats.median(num_lst))
            print(stats.maximum(num_lst))
        except ValueError as e:
            print(e)

    try:
        assert stats.median([1, 2, 3, 4, 5]) == 3
        assert stats.median([5, 1, 3]) == 3
        assert stats.median([4, 1, 3, 2]) == 2.5
        assert stats.median([7]) == 7
        assert stats.median([-2, -8, 0]) == -2
        assert stats.average([7]) == 7
        assert stats.average([1, 2, 3, 4, 5]) == 3
        assert stats.maximum([1, 2, 3, 4, 5]) == 5
        assert stats.maximum([-2, -8, 0]) == 0
        assert stats.average([]) is None
    except ValueError as e:
        print(e)