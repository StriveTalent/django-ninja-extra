from typing import List, Type, Union

from ninja_extra_v0.permissions.base import (
    BasePermission,
    OperandHolder,
    SingleOperandHolder,
)

PermissionType = Union[
    List[Type[BasePermission]], List[OperandHolder], List[SingleOperandHolder], List
]
