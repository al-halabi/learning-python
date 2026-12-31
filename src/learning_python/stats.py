def average(num_lst: list[float]) -> float:
    """Return the average of a non-empty list of numbers."""
    if len(num_lst) < 1:
        raise ValueError("The list is empty")
    return (sum(num_lst)/len(num_lst))

def median(num_lst: list[float])-> float:
    """ Return the median of a non-empty list of numbers. """ 
    if not num_lst:
        raise ValueError("The list is empty")
    num_lst_sorted = sorted(num_lst)
    num_by_2_index = int((len(num_lst_sorted)/2))
    if len(num_lst) % 2 == 0:
        rlt = (num_lst_sorted[num_by_2_index - 1] + num_lst_sorted[num_by_2_index])/2
    else:
        rlt = num_lst_sorted[num_by_2_index]
    return rlt

def maximum(num_lst: list[float]) -> float:
    """ Return the max of a non-empty list of numbers. """
    if len(num_lst) < 1:
        raise ValueError("The list is empty")
    return max(num_lst)
