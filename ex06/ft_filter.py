def ft_filter(function, iterable):
    """
    Reimplementation of filter built in function.
    If function is None only truthy items are yielded.
    Returns an iterator yielding the items of iterable
    for which function(item) is true.
    """
    if function is None:
        return (item for item in iterable if item)
    return (item for item in iterable if function(item))
