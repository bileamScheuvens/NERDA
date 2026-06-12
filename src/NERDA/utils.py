from typing import Callable
import inspect


def match_kwargs(function: Callable, **kwargs) -> dict:
    """Matches Arguments with Function

    Match keywords arguments with the arguments of a function.

    Args:
        function (function): Function to match arguments for.
        kwargs: keyword arguments to match against.

    Returns:
        dict: dictionary with matching arguments and their
        respective values.

    """
    signature = inspect.signature(function)

    return {k: v for k, v in kwargs.items() if k in signature.parameters}
