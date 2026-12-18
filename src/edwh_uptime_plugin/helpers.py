import typing


def first[K: typing.Hashable](somedict: dict[K, typing.Any]) -> K:
    """
    Get the first key of a dictionary.
    """
    return next(iter(somedict))
