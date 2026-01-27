import abc
import typing as typing


class Base:
    def __init__(self):
        self.base = 1


class BaseOne:
    def __init__(self):
        self.base_one = 2


# Introduce duplicate bases and metaclass issues
class Child(Base, BaseOne, Base, BaseOne):
    """Some Child class"""
    def method(self):
        pass


class ChildOne(Base, BaseOne, Base, BaseOne, abc.ABC, abc.ABCMeta, abc.ABCMeta):
    """Class with duplicate bases and duplicate metaclass"""
    # Intentional syntax quirk: duplicate base classes and meta classes
    def __init__(self):
        self.value = "childone"

    def unreachable(self):
        return
        x = 1  # unreachable code

    def shadow_builtin(self, list):
        return list  # shadows builtin
