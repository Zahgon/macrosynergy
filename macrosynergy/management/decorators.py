"""
Module housing decorators that are used to validate the arguments and return values of
functions.
"""

import inspect
import warnings
from functools import wraps
from typing import (
    Any,
    Callable,
    Dict,
    List,
    Optional,
    Tuple,
    Type,
    Union,
)

from macrosynergy import PYTHON_3_8_OR_LATER

if PYTHON_3_8_OR_LATER:
    from typing import get_args, get_origin
else:
    from typing_extensions import get_args, get_origin
from inspect import signature

import pandas as pd
import numpy as np
from packaging import version

try:
    from macrosynergy import __version__ as MSY_VERSION
except ImportError:
    try:
        from setup import VERSION as MSY_VERSION
    except ImportError:
        MSY_VERSION = "0.0.0"


def deprecate(
    new_func: Callable,
    deprecate_version: str,
    remove_after: str = None,
    message: str = None,
    macrosynergy_package_version: str = MSY_VERSION,
):
    """
    Decorator for deprecating a function.

    Parameters
    ----------
    new_func : callable
        The function that replaces the old one.
    deprecate_version : str
        The version in which the old function is deprecated.
    remove_after : str
        The version in which the old function is removed.
    message : str
        The message to display when the old function is called. This message must
        contain the following format strings: "{old_method}", "{deprecate_version}", and
        "{new_method}". If None, the default message is used.
    macrosynergy_package_version : str
        The version of the macrosynergy package. This is used to determine if the
        deprecation warning should be shown.

    Returns
    -------
    callable
        The decorated function.
    """

    def decorator(
        old_func,
        new_func=new_func,
        deprecate_version=deprecate_version,
        remove_after=remove_after,
        message=message,
        macrosynergy_package_version=macrosynergy_package_version,
    ):
        # if the message is none, use the default message
        pass

    return decorator


def is_matching_subscripted_type(value: Any, type_hint: Type[Any]) -> bool:
    """
    Implementation of `insinstance()` for type-hints imported from the `typing` module,
    and for subscripted types (e.g. `List[int]`, `Tuple[str, int]`, etc.).

    Parameters
    ----------
    value : Any
        The value to check.
    type_hint : Type[Any]
        The type hint to check against.

    Returns
    -------
    bool
        True if the value is of the type hint, False otherwise.
    """

    origin = get_origin(type_hint)
    args = get_args(type_hint)

    # handling lists
    if origin in [list, List]:
        if not isinstance(value, list):
            return False
        return all(isinstance(item, args[0]) for item in value)

    # tuples
    if origin in [tuple, Tuple]:
        if not isinstance(value, tuple) or len(value) != len(args):
            return False
        # don't switch order of get_origin and is_matching_subscripted_type, is
        # short-circuiting
        return all(
            [
                (get_origin(expected) and is_matching_subscripted_type(item, expected))
                or isinstance(item, expected)
                for item, expected in zip(value, args)
            ]
        )

    # dicts
    if origin in [dict, Dict]:
        if not isinstance(value, dict):
            return False
        key_type, value_type = args
        return all(
            [
                (get_origin(key_type) and is_matching_subscripted_type(k, key_type))
                or isinstance(k, key_type)
                or (isinstance(k, key_type) and isinstance(v, value_type))
                for k, v in value.items()
            ]
        )

    # unions and optionals
    if origin is Union:
        for possible_type in args:
            if get_origin(possible_type):  # is subscripted
                if is_matching_subscripted_type(value, possible_type):
                    return True
            elif isinstance(value, possible_type):
                return True
        return False

    return False


def get_expected_type(arg_type_hint: Type[Any]) -> List[str]:
    """
    Based on the type hint, return a list of strings that represent the type hint -
    including any nested type hints.

    Parameters
    ----------
    arg_type_hint : Type[Any]
        The type hint to get the expected types for.

    Returns
    -------
    List[str]
        A list of strings that represent the type hint.
    """
    pass


def argvalidation(func: Callable[..., Any]) -> Callable[..., Any]:
    """
    Decorator for validating the arguments and return value of a function.

    Parameters
    ----------
    func : Callable[..., Any]
        The function to validate.

    Returns
    -------
    Callable[..., Any]
        The decorated function.
    """

    def format_expected_type(expected_types: List[Any]) -> str:
        # format the expected types to read nicely, and to remove 'typing.' from the string
        pass

    @wraps(func)
    def validation_wrapper(*args: Any, **kwargs: Any) -> Any:
        pass

    return validation_wrapper


def argcopy(func: Callable) -> Callable:
    """
    Decorator for applying a "pass-by-value" method to the arguments of a function.

    Parameters
    ----------
    func : Callable
        The function to copy arguments for.

    Returns
    -------
    Callable
        The decorated function.
    """

    @wraps(func)
    def copy_wrapper(*args, **kwargs):
        pass

    return copy_wrapper
