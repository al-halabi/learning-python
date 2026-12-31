print("stats loaded")

def average(num_lst: list) -> float:
    # hint: it take a list of numbers and output the average
    if len(num_lst) < 1:
        raise ValueError("The list is empty")
    return (sum(num_lst)/len(num_lst))

def median(num_lst: list)-> int:
    # hint: it take a list of numbers and output the median value
    if len(num_lst) < 1:
        raise ValueError("The list is empty")
    num_lst_sorted = sorted(num_lst)
    num_by_2_index = int((len(num_lst)/2))
    if len(num_lst) % 2 == 0:
        rlt = (num_lst[num_by_2_index - 1] + num_lst[num_by_2_index])/2
    else:
        rlt = num_lst[num_by_2_index]
    return rlt

def maximum(num_lst: list) -> int:
    # hint: it take a list of numbers and output the max value
    if len(num_lst) < 1:
        raise ValueError("The list is empty")
    return max(num_lst)
