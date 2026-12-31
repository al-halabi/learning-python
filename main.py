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
