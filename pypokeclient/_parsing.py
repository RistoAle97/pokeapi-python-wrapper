from functools import cache
from types import GenericAlias
from typing import Any, cast

from pydantic import TypeAdapter


@cache
def _get_adapter(type_: Any) -> TypeAdapter[Any]:
    return TypeAdapter(type_)


def parse_json[T](model: type[T], content: bytes) -> T:
    return cast(T, _get_adapter(model).validate_json(content))


def parse_json_list[T](model: type[T], content: bytes) -> list[T]:
    list_model = GenericAlias(list, model)
    return cast(list[T], _get_adapter(list_model).validate_json(content))
