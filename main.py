def bubble_sort(items):
    """Sort the values in ascending order using bubble sort.

    Args:
        items: An iterable of comparable values.

    Returns:
        A new list containing the values in ascending order.
    """
    # This function has been refactored.
    items = list(items)
    for i in range(len(items) - 1):
        swapped = False
        for j in range(len(items) - 1 - i):
            if items[j] > items[j + 1]:
                items[j], items[j + 1] = items[j + 1], items[j]
                swapped = True
        if not swapped:
            break
    return items


def sum_of_squares(numbers):
    """Calculate the sum of the squares of the supplied numbers.

    Args:
        numbers: An iterable of numbers.

    Returns:
        The sum of each number multiplied by itself.
    """
    # This function has been simplified.
    return sum(n * n for n in numbers)
