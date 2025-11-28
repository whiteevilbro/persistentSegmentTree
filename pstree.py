from __future__ import annotations

from collections.abc import MutableSequence
from typing import Generic, TypeVar

T = TypeVar('T')

class PMaxSTree(Generic[T]):
    def __init__(self,
                 start: int, end: int,
                 left: PMaxSTree[T] | None,
                 right: PMaxSTree[T] | None,
                 val: T):
        self.__start: int = start
        self.__end: int = end
        self.__left: PMaxSTree[T] | None = left
        self.__right: PMaxSTree[T] | None = right
        self.__val: T = val

    @staticmethod
    def build(col: MutableSequence[T], start: int = 0, end: int | None = None) -> PMaxSTree[T]:
        end = len(col) if end is None else end
        current = [PMaxSTree(start=i, end=i+1,
                             left=None, right=None,
                             val=col[i]) for i in range(start, end)]
        new = list()
        while len(current) > 1:
            for i in range(0, len(current) - 1, 2):
                left, right = current[i], current[i + 1]
                assert left.__end == right.__start
                new.append(PMaxSTree(start=left.__start, end=right.__end,
                                     left=left, right=right,
                                     val=left.__val + right.__val))
            if len(current) % 2:
                new.append(current[-1])
            current, new = new, current
            new.clear()
        return current[0]


    def update(self, index: int, element: T) -> PMaxSTree[T]:
        if self.__end - self.__start <= 1:
            return PMaxSTree(
                             start=self.__start, end=self.__end,
                             left=None, right=None,
                             val=element)
        assert self.__left.__end == self.__right.__start
        if index >= self.__left.__end:
            new_right = self.__right.update(index, element)
            return PMaxSTree(
                             start=self.__start, end=self.__end,
                             left=self.__left, right=new_right,
                             val=self.__left.__val + new_right.__val)
        else:
            new_left = self.__left.update(index, element)
            return PMaxSTree(start=self.__start, end=self.__end,
                             left=new_left, right=self.__right,
                             val=new_left.__val + self.__right.__val)

    def sum(self, start: int = 0, end: int = None) -> T:
        end = self.__end if end is None else end
        assert start >= self.__start
        assert end <= self.__end
        if start > end:
            raise ValueError()
        if self.__start == start and self.__end == end:
            return self.__val
        left, right = 0, 0

        assert self.__left.__end == self.__right.__start
        if start < self.__left.__end:
            left = self.__left.sum(start, min(self.__left.__end, end))
        if self.__right.__start < end:
            right = self.__right.sum(max(start, self.__right.__start), end)
        return left + right

    def __repr__(self):
        return f'PSTN {self.__val} [{self.__start}:{self.__end}]'

    def __str__(self):
        l, r = '', ''
        if self.__left:
            l = str(self.__left)
        elif not self.__right:
            l = str(self.__val)
        if self.__right:
            r = str(self.__right)
        return f'{l} {r}'